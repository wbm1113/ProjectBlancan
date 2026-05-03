"""
LangGraph workflow: room design briefs with separated state buckets (master / area / sprite).

State separation (prompt hygiene):
  master  — design guide + strategic memo + area-bridge directives (cross-area norms).
  area    — room catalog, iteration, architect notes, briefs, quality-loop flags.
  sprite  — raw manifest, handbook, consult queue (never mixed into master prompts).

Flow:
  master_strategist (design guide ONLY — no area/sprite)
    -> sprite_load -> sprite_expert_handbook
    -> area_orchestrator (master memo + thin area index — no sprite)
    -> architect -> designer -> [sprite_consult] -> quality_gate -> [revision] | iterator

Runtime knobs (paths/model/max rooms): constants near ``PROJECT_ROOT`` below.
``generated_room_briefs.md`` is per-room briefs only (no pipeline memos; sprite/quality appendices stripped on export).
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from typing import Any, List, Literal, Optional, Tuple, TypedDict

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from quality_governance import (
    format_quality_report,
    registry_filename_violations,
    run_faithfulness_judge,
)

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent

DESIGN_GUIDE_FILE = "master_design_plans.md"
ROOM_CATALOG_MASTER_FILE = "undergrowth_master_plans.md"
AREA_DISPLAY_NAME = "Undergrowth"

SPRITE_RESOURCES_ROOT = Path(
    r"C:\Users\wbm11\OneDrive\Desktop\Tunnels\Tunnels\Assets\Resources\Sprite"
)
SPRITE_MANIFEST_FILE = "manifest.json"
SPRITE_FOLDER_SCAN_MAX_FILES = 2000

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tga", ".psd"}
SPRITE_QUERY_MARKER = "SPRITE_QUERY:"
NEIGHBOR_BRIEF_CLIP_CHARS = 400

MAX_ROOM_QUALITY_ATTEMPTS = 1
FAITHFULNESS_PASS_THRESHOLD = 0.5

# Parsed-catalog cap for cheaper/smoke runs. ``0`` = use every room after parsing.
# Set to ``1`` for a first-run smoke test.
MAX_ROOMS = 0

# Detailed run log in Markdown (human-readable).
TRACE_ENABLED = True
TRACE_DIRNAME = "logs"
TRACE_TEXT_CHAR_LIMIT = 12000

# --- LangGraph node IDs (use everywhere: compile_graph, _invoke_llm, traces) ---
NODE_MASTER_STRATEGIST = "master_strategist"
NODE_SPRITE_LOAD = "sprite_load"
NODE_SPRITE_EXPERT_HANDBOOK = "sprite_expert_handbook"
NODE_AREA_ORCHESTRATOR = "area_orchestrator"
NODE_ARCHITECT = "architect"
NODE_DESIGNER = "designer"
NODE_SPRITE_CONSULT = "sprite_consult"
NODE_QUALITY_GATE = "quality_gate"
NODE_ITERATOR = "iterator"

# Route labels for trace payloads (not LangGraph API keys)
ROUTE_AFTER_DESIGNER = "after_designer"
ROUTE_AFTER_QUALITY_GATE = "after_quality_gate"
ROUTE_AFTER_ITERATOR = "after_iterator"
ROUTE_TARGET_END = "__end__"

# Pipeline markdown markers (must stay aligned with ``quality_governance.format_quality_report`` title)
MARKDOWN_H_SPRITE_EXPERT_CONSULTATION = "### Sprite expert consultation"
MARKDOWN_H_AUTOMATED_QUALITY = "### Automated quality governance"
EXPORT_STRIP_PREFIX_SPRITE_CONSULT = f"\n\n{MARKDOWN_H_SPRITE_EXPERT_CONSULTATION}"
EXPORT_STRIP_PREFIX_QUALITY = f"\n\n{MARKDOWN_H_AUTOMATED_QUALITY}"
SPRITE_CONSULT_APPEND_SEPARATOR = f"\n\n{MARKDOWN_H_SPRITE_EXPERT_CONSULTATION}\n\n"


class RoomCatalogEntry(TypedDict):
    room_key: str
    playthrough_order: int
    status_in_doc: str
    section_markdown: str


class RoomPlan(TypedDict):
    playthrough_order: int
    room_key: str
    title: str
    summary: str
    status_in_doc: str
    brief_status: str


class MasterContext(TypedDict, total=False):
    """Global design norms only — sprite registry never belongs here."""
    design_guide: str
    # Populated by master_strategist_node (reads ONLY design_guide).
    master_strategic_memo: str
    # Populated by area_orchestrator_node (reads master memo + area index only).
    area_bridge_directives: str


class AreaContext(TypedDict, total=False):
    """Single-area room pipeline state."""
    area_name: str
    room_catalog: List[RoomCatalogEntry]
    rooms: List[RoomPlan]
    current_room_index: int
    architect_notes: str
    feedback: Optional[str]
    room_quality_attempt: int
    pending_revision: bool
    quality_feedback: str


class SpriteContext(TypedDict, total=False):
    """Asset registry domain — isolated from master copy."""
    manifest_full: str
    expert_handbook: str
    consult_query: str


class AreaState(TypedDict, total=False):
    master: MasterContext
    area: AreaContext
    sprite: SpriteContext


_TRACE_LOG_PATH: Optional[Path] = None
_FLOW_LOG_PATH: Optional[Path] = None
_PENDING_LLM_REQUESTS: dict[str, str] = {}


def _master(state: AreaState) -> MasterContext:
    return state.get("master") or {}


def _area(state: AreaState) -> AreaContext:
    return state.get("area") or {}


def _sprite(state: AreaState) -> SpriteContext:
    return state.get("sprite") or {}


def _resolve_project_path(name_or_path: str) -> Path:
    candidate = Path(name_or_path)
    return candidate if candidate.is_absolute() else (PROJECT_ROOT / candidate)


def _clip_text(text: str, limit: int = TRACE_TEXT_CHAR_LIMIT) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n...[truncated {len(text) - limit} chars]"


def _append_trace(lines: List[str]) -> None:
    if not TRACE_ENABLED or _TRACE_LOG_PATH is None:
        return
    try:
        with _TRACE_LOG_PATH.open("a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    except Exception:
        # Trace logging must never break content generation.
        pass


def _append_flow(line: str) -> None:
    if not TRACE_ENABLED or _FLOW_LOG_PATH is None:
        return
    try:
        with _FLOW_LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        # Flow logging must never break content generation.
        pass


def _trace(event: str, **payload: Any) -> None:
    trace_timestamp_iso = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    if event == "llm_request":
        node = str(payload.get("node", "unknown"))
        _PENDING_LLM_REQUESTS[node] = str(payload.get("prompt", ""))
        return
    if event == "llm_response":
        node = str(payload.get("node", "unknown"))
        request = _PENDING_LLM_REQUESTS.pop(node, "")
        response = str(payload.get("response", ""))
        purpose = _LLM_STEP_PURPOSE.get(node, "LLM generation")
        model_id = _anthropic_model_label()
        _append_flow(
            f"- [{trace_timestamp_iso}] LLM · graph node `{node}` → Anthropic Messages · **{purpose}** · "
            f"model `{model_id}` · {len(request)} req → {len(response)} resp chars"
        )
        _append_trace(
            [
                f"### LLM call — {trace_timestamp_iso}",
                f"- **Caller (graph node):** `{node}`",
                f"- **Step:** {purpose}",
                f"- **Provider:** Anthropic Messages API (shared `ChatAnthropic` client)",
                f"- **Model:** `{model_id}`",
                f"- request chars: {len(request)}",
                f"- response chars: {len(response)}",
                "- request:",
                "```text",
                _clip_text(request),
                "```",
                "- response:",
                "```text",
                _clip_text(response),
                "```",
                "",
            ]
        )
        return
    if event == "run_start":
        _append_flow(
            f"## Run started — {trace_timestamp_iso}\n"
            f"- thread `{payload.get('thread_id', '')}`, rooms={payload.get('parsed_rooms', '')}, "
            f"max={payload.get('max_rooms', '')}"
        )
        _append_trace(
            [
                f"## Run started — {trace_timestamp_iso}",
                f"- thread id: `{payload.get('thread_id', '')}`",
                f"- parsed rooms: {payload.get('parsed_rooms', '')}",
                f"- max rooms: {payload.get('max_rooms', '')}",
                f"- catalog file: `{payload.get('catalog_file', '')}`",
                f"- guide file: `{payload.get('guide_file', '')}`",
                "",
            ]
        )
        return
    if event == "run_complete":
        _append_flow(
            f"## Run complete — {trace_timestamp_iso}\n"
            f"- rooms written: {payload.get('rooms_written', '')}\n"
        )
        _append_trace(
            [
                f"## Run complete — {trace_timestamp_iso}",
                f"- rooms written: {payload.get('rooms_written', '')}",
                f"- output file: `{payload.get('output_file', '')}`",
                "",
            ]
        )
        return
    if event == "route_decision":
        desc = (
            f"route `{payload.get('route', '')}` -> `{payload.get('next_node', '')}`"
        )
        _append_flow(
            f"- [{trace_timestamp_iso}] Route decision: `{payload.get('route', '')}` -> `{payload.get('next_node', '')}`"
        )
    elif event == "node_done":
        desc = f"node done `{payload.get('node', '')}`"
        _append_flow(f"- [{trace_timestamp_iso}] Node done: `{payload.get('node', '')}`")
    elif event == "node_output":
        desc = f"node output `{payload.get('node', '')}`"
        _append_flow(f"- [{trace_timestamp_iso}] Action: node `{payload.get('node', '')}` produced state update")
    elif event == "quality_eval":
        desc = (
            f"quality eval room `{payload.get('room_key', '')}` "
            f"(pass={payload.get('gate_pass', '')}, score={payload.get('faithfulness_score', '')})"
        )
        _append_flow(
            f"- [{trace_timestamp_iso}] Quality eval: room `{payload.get('room_key', '')}` "
            f"pass={payload.get('gate_pass', '')}, faithfulness={payload.get('faithfulness_score', '')}"
        )
    else:
        desc = event
        _append_flow(f"- [{trace_timestamp_iso}] Action: {event}")
    _append_trace(
        [
            f"- action ({trace_timestamp_iso}): {desc}",
            f"  - details: `{_clip_text(str(payload), 2000)}`",
        ]
    )


def parse_room_catalog_markdown(content: str) -> List[RoomCatalogEntry]:
    rooms: List[RoomCatalogEntry] = []
    lines = content.splitlines()
    header = re.compile(r"^###\s+\d+\.\s+(\S+)\s+`\s*\[(\d+)\]\s*`\s*$")

    i = 0
    while i < len(lines):
        header_match = header.match(lines[i])
        if header_match:
            room_key, order_s = header_match.group(1), header_match.group(2)
            order = int(order_s)
            i += 1
            status_in_doc = "Unknown"
            body_lines: List[str] = []
            while i < len(lines) and not lines[i].startswith("### "):
                line = lines[i]
                if line.startswith("**Status:"):
                    status_in_doc = line.split(":", 1)[1].strip().strip("*").strip()
                body_lines.append(line)
                i += 1
            rooms.append(
                RoomCatalogEntry(
                    room_key=room_key,
                    playthrough_order=order,
                    status_in_doc=status_in_doc,
                    section_markdown="\n".join(body_lines).strip(),
                )
            )
            continue
        i += 1

    rooms.sort(key=lambda r: r["playthrough_order"])
    return rooms


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def scan_sprite_folder(root: Path, max_files: int) -> str:
    if not root.is_dir():
        return (
            f"Sprite root not found or not a directory: {root}\n"
            "Edit SPRITE_RESOURCES_ROOT in graph.py."
        )

    paths = sorted(
        p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )[:max_files]

    lines = [
        f"No `{SPRITE_MANIFEST_FILE}` found under {root}.",
        f"Listing up to {max_files} image files (recursive) as a fallback inventory:",
        "",
    ]
    for image_path in paths:
        try:
            rel = image_path.relative_to(root)
        except ValueError:
            rel = image_path
        lines.append(f"- {rel.as_posix()}")
    if not paths:
        lines.append("(No image files matched common extensions.)")
    elif len(paths) >= max_files:
        lines.append("")
        lines.append("(Truncated; add manifest.json for structured metadata.)")
    return "\n".join(lines)


def load_sprite_manifest_full_text() -> str:
    manifest_path = SPRITE_RESOURCES_ROOT / SPRITE_MANIFEST_FILE
    if manifest_path.is_file():
        return manifest_path.read_text(encoding="utf-8")
    return scan_sprite_folder(SPRITE_RESOURCES_ROOT, SPRITE_FOLDER_SCAN_MAX_FILES)


llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0.7)


def _anthropic_model_label() -> str:
    for attr in ("model", "model_name", "model_id"):
        attr_value = getattr(llm, attr, None)
        if attr_value:
            return str(attr_value)
    return "claude-sonnet-4-6"


# One-line explanation for flow log / trace (graph node → shared Anthropic client).
_LLM_STEP_PURPOSE: dict[str, str] = {
    NODE_MASTER_STRATEGIST: "strategic memo from design guide only (no area/sprite)",
    NODE_SPRITE_EXPERT_HANDBOOK: "sprite handbook distilled from manifest scan",
    NODE_AREA_ORCHESTRATOR: "area bridge notes from memo + room index",
    NODE_ARCHITECT: "area sequencing notes (uses sprite handbook, not raw manifest)",
    NODE_DESIGNER: "room design brief for current catalog room",
    NODE_SPRITE_CONSULT: "manifest-grounded answer for SPRITE_QUERY",
}


def _invoke_llm(prompt: str, *, node: str) -> Any:
    _trace(
        "llm_request",
        node=node,
        prompt_chars=len(prompt),
        prompt=_clip_text(prompt),
    )
    response = llm.invoke(prompt)
    resp_text = getattr(response, "content", str(response))
    if isinstance(resp_text, list):
        resp_text = "".join(
            getattr(b, "text", str(b)) if not isinstance(b, str) else b for b in resp_text
        )
    _trace(
        "llm_response",
        node=node,
        response_chars=len(resp_text),
        response=_clip_text(resp_text),
    )
    return response


def _response_text(response: Any) -> str:
    text = getattr(response, "content", str(response))
    if isinstance(text, list):
        text = "".join(
            getattr(b, "text", str(b)) if not isinstance(b, str) else b for b in text
        )
    return text


def master_strategist_node(state: AreaState) -> dict:
    """
    Master-design agent: consumes ONLY the design guide from ``master``.
    Intentionally does not call ``_area`` or ``_sprite`` — keeps context sterile.
    """
    print("--- MASTER STRATEGIST (design guide only, no area/sprite) ---")
    design_guide = (_master(state).get("design_guide") or "").strip()
    if not design_guide:
        master_out = dict(_master(state))
        master_out["master_strategic_memo"] = "(Design guide empty.)"
        return {"master": master_out}

    prompt = (
        "You are the MASTER DESIGN STRATEGIST for the game Tunnels.\n"
        "You ONLY receive the DESIGN GUIDE below. You do not know this area's room list, "
        "layout, or any sprite/asset registry.\n\n"
        "Write **compact internal notes** for the architect/designer (2–4 short paragraphs, "
        "under ~350 words). Plain prose only.\n"
        "**Do not** use letterhead (To/From/Re), document titles, '# Strategic Memo', tables, "
        "numbered 'directive' reports, or external-memo formatting. This text is pipeline scratch "
        "space, not a deck or email.\n"
        "Cover: tone, non‑negotiable constraints, vocabulary, and what room briefs must avoid. "
        "Do not prescribe formats room outputs should copy.\n\n"
        f"DESIGN GUIDE:\n{design_guide}"
    )
    response = _invoke_llm(prompt, node=NODE_MASTER_STRATEGIST)
    text = _response_text(response).strip()
    master_out = dict(_master(state))
    master_out["master_strategic_memo"] = text
    _trace("node_output", node=NODE_MASTER_STRATEGIST, memo_chars=len(text))
    return {"master": master_out}


def sprite_load_node(state: AreaState) -> dict:
    print("--- SPRITE LOAD: manifest -> state.sprite only ---")
    full_text = load_sprite_manifest_full_text()
    sprite_ctx = dict(_sprite(state))
    sprite_ctx["manifest_full"] = full_text
    _trace("node_output", node=NODE_SPRITE_LOAD, manifest_chars=len(full_text))
    return {"sprite": sprite_ctx}


def sprite_expert_handbook_node(state: AreaState) -> dict:
    print("--- SPRITE EXPERT (handbook): catalog -> handbook in sprite bucket ---")
    sprite_ctx = _sprite(state)
    manifest = sprite_ctx.get("manifest_full") or "(empty)"
    prompt = (
        "You are the Sprite & 2D Asset Expert for the game Tunnels.\n"
        "You have the authoritative manifest / inventory below. Other agents will NOT "
        "receive this full dump; they only get YOUR handbook via the sprite context channel.\n\n"
        "TASK: Write a concise **Sprite & Asset Handbook** for level-design agents:\n"
        "- How the catalog is organized (folders, categories, naming patterns).\n"
        "- Guidance on picking assets for rooms (mood, biome, hazards) without inventing filenames.\n"
        "- 20–40 representative asset names or paths pulled FROM the manifest below (real strings only).\n"
        "- Note gaps or ambiguous regions honestly.\n"
        "Keep it under ~2500 words unless the catalog is tiny.\n\n"
        "FULL MANIFEST / INVENTORY:\n"
        f"{manifest}"
    )
    response = _invoke_llm(prompt, node=NODE_SPRITE_EXPERT_HANDBOOK)
    text = _response_text(response).strip()
    sprite_out = dict(sprite_ctx)
    sprite_out["expert_handbook"] = text
    _trace("node_output", node=NODE_SPRITE_EXPERT_HANDBOOK, handbook_chars=len(text))
    return {"sprite": sprite_out}


def area_orchestrator_node(state: AreaState) -> dict:
    """
    Area-bridge agent: master strategic memo + design norms + thin area index.
    Does not read ``_sprite`` — sprite channel stays separate until architect/designer.
    """
    print("--- AREA ORCHESTRATOR (master + area index, no sprite) ---")
    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    keys = [entry["room_key"] for entry in catalog]
    preview = ", ".join(keys[:40]) + (" …" if len(keys) > 40 else "")
    master_ctx = _master(state)
    memo = master_ctx.get("master_strategic_memo") or "(Run master_strategist first.)"
    dg_excerpt = (master_ctx.get("design_guide") or "")[:2800]
    prompt = (
        "You are the AREA ORCHESTRATOR for Tunnels level design.\n"
        "You bridge GLOBAL master intent with THIS AREA's room list.\n"
        "You do NOT see sprite registries or asset handbooks — only names/ordering below.\n\n"
        f"Area: {area_ctx.get('area_name', 'Unknown')} — {len(catalog)} rooms.\n"
        f"Room keys (order): {preview}\n\n"
        "MASTER — STRATEGIC MEMO (from master strategist):\n"
        f"{memo}\n\n"
        "MASTER — DESIGN GUIDE (excerpt):\n"
        f"{dg_excerpt}\n\n"
        "Write **area bridge notes** for the Architect and Designer only: internal scratch, "
        "not a formal report (under ~600 words).\n"
        "**Do not** use report titles, 'BRIDGE DIRECTIVES' banners, markdown tables, multi-page "
        "outlines, or '### SECTION' structure. Prefer 6–10 short lines or very short paragraphs.\n"
        "Cover: sequencing for this room list, relation to the strategic memo, save/pacing/stub "
        "priorities, and: real paths from sprite channel / SPRITE_QUERY; proposed assets = no "
        "image extensions.\n"
    )
    response = _invoke_llm(prompt, node=NODE_AREA_ORCHESTRATOR)
    text = _response_text(response).strip()
    master_out = dict(master_ctx)
    master_out["area_bridge_directives"] = text
    _trace(
        "node_output",
        node=NODE_AREA_ORCHESTRATOR,
        directives_chars=len(text),
        room_count=len(catalog),
    )
    return {"master": master_out}


def architect_node(state: AreaState) -> dict:
    """Area specialist: sequencing across the catalog; pulls handbook from sprite bucket only here."""
    print("--- ARCHITECT (area + controlled sprite handbook read) ---")
    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    master_ctx = _master(state)
    sprite_ctx = _sprite(state)
    area_name = area_ctx.get("area_name", "this area")
    rows = "\n".join(
        f"- {entry['playthrough_order']}: {entry['room_key']} ({entry['status_in_doc']})"
        for entry in catalog
    )
    handbook = sprite_ctx.get("expert_handbook") or "(Sprite handbook not ready.)"
    prompt = (
        f"You are the lead level-design ARCHITECT for area '{area_name}' (Tunnels).\n"
        "You are the area specialist: focus on sequencing and flow across THIS catalog.\n\n"
        "MASTER — STRATEGIC MEMO:\n"
        f"{master_ctx.get('master_strategic_memo', '(none)')}\n\n"
        "MASTER — AREA BRIDGE DIRECTIVES:\n"
        f"{master_ctx.get('area_bridge_directives', '(none)')}\n\n"
        "MASTER — DESIGN GUIDE (full rules):\n"
        f"{master_ctx.get('design_guide', '')}\n\n"
        "AREA — ROOM INDEX:\n"
        f"{rows}\n\n"
        "SPRITE CHANNEL — ASSET HANDBOOK (for vocabulary only; not the raw registry):\n"
        f"{handbook}\n\n"
        "TASK: 1–2 short paragraphs only: arc, stubs, pacing, combat vs puzzle placement. "
        "No report template, no tables, no per-room rubric lists.\n"
    )
    response = _invoke_llm(prompt, node=NODE_ARCHITECT)
    area_out = dict(area_ctx)
    architect_notes = _response_text(response)
    area_out["architect_notes"] = architect_notes
    _trace(
        "node_output",
        node=NODE_ARCHITECT,
        notes_chars=len(architect_notes),
        room_count=len(catalog),
    )
    return {"area": area_out}


def _neighbor_blurb(rooms: List[RoomPlan], room_index: int) -> str:
    if room_index <= 0 or room_index - 1 >= len(rooms):
        return "(none  - start of catalog or not generated yet)"
    prior_room = rooms[room_index - 1]
    summary_text = prior_room["summary"]
    cap = NEIGHBOR_BRIEF_CLIP_CHARS
    clipped = summary_text[:cap] + ("..." if len(summary_text) > cap else "")
    return f"{prior_room['room_key']}: {clipped}"


def extract_sprite_query(brief_text: str) -> Tuple[str, Optional[str]]:
    if SPRITE_QUERY_MARKER not in brief_text:
        return brief_text.strip(), None
    marker_offset = brief_text.index(SPRITE_QUERY_MARKER)
    head = brief_text[:marker_offset].strip()
    tail = brief_text[marker_offset + len(SPRITE_QUERY_MARKER) :].strip()
    if not tail:
        return head, None
    query = tail.split("\n\n")[0].strip()
    return head, query or None


def designer_node(state: AreaState) -> dict:
    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    room_index = int(area_ctx.get("current_room_index") or 0)
    if room_index >= len(catalog):
        print("--- DESIGNER: skip (index past catalog) ---")
        return {}

    master_ctx = _master(state)
    sprite_ctx = _sprite(state)
    room = catalog[room_index]
    area_name = area_ctx.get("area_name", "this area")
    print(f"--- DESIGNER (area room loop): {room['room_key']} [{room['playthrough_order']}] ---")

    prev_name = (
        catalog[room_index - 1]["room_key"]
        if room_index > 0
        else "(before this catalog  - prior area)"
    )
    next_name = (
        catalog[room_index + 1]["room_key"]
        if room_index + 1 < len(catalog)
        else "(after this catalog  - next area)"
    )

    handbook = sprite_ctx.get("expert_handbook") or "(none)"
    memo = master_ctx.get("master_strategic_memo", "")
    bridge = master_ctx.get("area_bridge_directives", "")
    quality_feedback_text = (area_ctx.get("quality_feedback") or "").strip()
    revision_note = ""
    if area_ctx.get("pending_revision") and quality_feedback_text:
        revision_note = (
            "\n\nQUALITY GATE — revise the brief:\n"
            f"{quality_feedback_text}\n"
        )

    prompt = (
        f"You write ROOM DESIGN BRIEFS for '{area_name}' (Tunnels).\n"
        "MASTER — STRATEGIC MEMO:\n"
        f"{memo}\n\n"
        "MASTER — AREA BRIDGE DIRECTIVES:\n"
        f"{bridge}\n\n"
        "MASTER — DESIGN GUIDE (obey completely):\n"
        f"{master_ctx.get('design_guide', '')}\n\n"
        f"{revision_note}"
        "AREA — ARCHITECT NOTES:\n"
        f"{area_ctx.get('architect_notes', '(none)')}\n\n"
        "SPRITE CHANNEL — ASSET HANDBOOK (not the raw manifest):\n"
        f"{handbook}\n\n"
        f"AREA — CURRENT ROOM: {room['room_key']}\n"
        f"Playthrough order: {room['playthrough_order']}\n"
        f"Status in source doc: {room['status_in_doc']}\n\n"
        "AREA — SOURCE SECTION (facts):\n"
        f"{room['section_markdown']}\n\n"
        f"ROOM BEFORE: {prev_name}\n"
        f"ROOM AFTER: {next_name}\n"
        "PREVIOUS BRIEF (avoid repeating the same beat):\n"
        f"{_neighbor_blurb(area_ctx.get('rooms') or [], room_index)}\n\n"
        "OUTPUT — **only** the room design brief below (this is what designers/implementation read).\n"
        "- **1–2 short paragraphs** of plain prose (target 120–220 words; hard cap 280).\n"
        "- Keep sentences compact and concrete: layout + gameplay intent + atmosphere, no extra scene-setting.\n"
        "- **No** meta sections (do not echo \"strategic memo\", \"8–12 bullets\", checklist rubrics, or "
        "upstream formatting instructions).\n"
        "- **No** long bullet lists unless a few lines cite **real** manifest paths copied from the handbook.\n"
        "**Manifest rule (automated):** Any token that looks like a real file (`something.png`, "
        "`Folder/name.jpg`, …) is checked against the sprite manifest. For **new / proposed / "
        "hypothetical** art, audio, or VFX, use plain descriptive names **without** `.png` `.jpg` "
        "`.jpeg` `.tga` `.psd` (e.g. `undergrowth drip decal set — new`). Use exact handbook strings "
        "**with** extensions only when naming assets that actually ship.\n"
        "Follow the design guide in substance; do not reproduce its outline as your answer.\n"
        "Optional: after the brief, use the SPRITE_QUERY block only if you need manifest-backed names.\n\n"
        f"{SPRITE_QUERY_MARKER}\n"
        "<question>\n"
    )

    response = _invoke_llm(prompt, node=NODE_DESIGNER)
    raw_brief = _response_text(response).strip()
    brief_body, sprite_consult_query = extract_sprite_query(raw_brief)

    new_plan: RoomPlan = RoomPlan(
        playthrough_order=room["playthrough_order"],
        room_key=room["room_key"],
        title=room["room_key"],
        summary=brief_body,
        status_in_doc=room["status_in_doc"],
        brief_status="Draft",
    )

    rooms = list(area_ctx.get("rooms") or [])
    if area_ctx.get("pending_revision") and rooms:
        rooms = rooms[:-1]
    rooms = rooms + [new_plan]

    sprite_out = dict(sprite_ctx)
    sprite_out["consult_query"] = sprite_consult_query or ""

    area_out = dict(area_ctx)
    area_out["rooms"] = rooms
    area_out["pending_revision"] = False
    area_out["quality_feedback"] = ""

    if sprite_consult_query:
        print(f"--- DESIGNER: sprite consult queued ({len(sprite_consult_query)} chars) ---")
    _trace(
        "node_output",
        node=NODE_DESIGNER,
        room_key=room["room_key"],
        room_index=room_index,
        brief_chars=len(brief_body),
        consult_queued=bool(sprite_consult_query),
        consult_query=_clip_text(sprite_consult_query or "", 4000),
        pending_revision=bool(area_ctx.get("pending_revision")),
    )

    return {"area": area_out, "sprite": sprite_out}


def sprite_consult_node(state: AreaState) -> dict:
    sprite_ctx = _sprite(state)
    consult_question = (sprite_ctx.get("consult_query") or "").strip()
    if not consult_question:
        sprite_out = dict(sprite_ctx)
        sprite_out["consult_query"] = ""
        _trace("node_output", node=NODE_SPRITE_CONSULT, consulted=False)
        return {"sprite": sprite_out}

    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    room_index = max(0, min(int(area_ctx.get("current_room_index") or 0), len(catalog) - 1))
    room = catalog[room_index]
    manifest = sprite_ctx.get("manifest_full") or "(empty)"

    print(f"--- SPRITE EXPERT (consult, sprite state only): {room['room_key']} ---")

    rooms = list(area_ctx.get("rooms") or [])
    latest_brief = rooms[-1]["summary"] if rooms else ""

    prompt = (
        "Sprite & Asset Expert — answer ONLY from manifest below.\n\n"
        f"ROOM: {room['room_key']}\n"
        f"BRIEF:\n{latest_brief}\n\n"
        f"QUESTION:\n{consult_question}\n\n"
        "MANIFEST:\n"
        f"{manifest}"
    )
    response = _invoke_llm(prompt, node=NODE_SPRITE_CONSULT)
    answer = _response_text(response).strip()

    if rooms:
        last = dict(rooms[-1])
        last["summary"] = (
            last["summary"] + SPRITE_CONSULT_APPEND_SEPARATOR + answer
        )
        rooms[-1] = last  # type: ignore[assignment]

    sprite_out = dict(sprite_ctx)
    sprite_out["consult_query"] = ""
    area_out = dict(area_ctx)
    area_out["rooms"] = rooms
    _trace(
        "node_output",
        node=NODE_SPRITE_CONSULT,
        consulted=True,
        room_key=room["room_key"],
        query_chars=len(consult_question),
        answer_chars=len(answer),
    )
    return {"sprite": sprite_out, "area": area_out}


def quality_gate_node(state: AreaState) -> dict:
    print("--- QUALITY GATE ---")
    area_ctx = _area(state)
    master_ctx = _master(state)
    sprite_ctx = _sprite(state)
    catalog = area_ctx.get("room_catalog") or []
    room_index = max(0, min(int(area_ctx.get("current_room_index") or 0), len(catalog) - 1))
    room = catalog[room_index]
    rooms = list(area_ctx.get("rooms") or [])
    if not rooms:
        return {}

    manifest_blob = sprite_ctx.get("manifest_full") or ""
    brief = rooms[-1]["summary"]
    attempt = int(area_ctx.get("room_quality_attempt") or 0)

    violations = registry_filename_violations(brief, manifest_blob)
    registry_clean = len(violations) == 0

    score, reason = run_faithfulness_judge(
        room_key=room["room_key"],
        brief_text=brief,
        room_section_markdown=room["section_markdown"],
        design_guide=master_ctx.get("design_guide", ""),
    )
    faith_ok = score >= FAITHFULNESS_PASS_THRESHOLD
    gate_pass = registry_clean and faith_ok
    _trace(
        "quality_eval",
        node=NODE_QUALITY_GATE,
        room_key=room["room_key"],
        attempt=attempt,
        gate_pass=gate_pass,
        registry_clean=registry_clean,
        violations=violations[:20],
        faithfulness_score=score,
        faithfulness_reason=_clip_text(reason, 4000),
    )

    if not gate_pass and attempt < MAX_ROOM_QUALITY_ATTEMPTS:
        feedback_lines: List[str] = []
        if not registry_clean:
            feedback_lines.append(
                "Registry: these tokens look like asset files but are not in the manifest: "
                + ", ".join(violations[:20])
            )
            feedback_lines.append(
                "Fix: remove fake paths, or describe proposed/new assets without image extensions "
                "(e.g. `moss floor variant — new`). Only use `.png`/`.jpg`/etc. when copying a real "
                "path from the sprite handbook."
            )
        if not faith_ok:
            feedback_lines.append(
                f"Faithfulness {score:.2f} (need >= {FAITHFULNESS_PASS_THRESHOLD}). {reason[:800]}"
            )
        area_out = dict(area_ctx)
        area_out["room_quality_attempt"] = attempt + 1
        area_out["pending_revision"] = True
        area_out["quality_feedback"] = "\n".join(feedback_lines)
        _trace(
            "node_output",
            node=NODE_QUALITY_GATE,
            action="request_revision",
            next_attempt=attempt + 1,
            feedback=_clip_text(area_out["quality_feedback"], 4000),
        )
        return {"area": area_out}

    report = format_quality_report(
        registry_clean=registry_clean,
        violations=violations,
        faithfulness_score=score,
        faithfulness_reason=reason,
        attempted_revision=attempt > 0,
    )
    last = dict(rooms[-1])
    last["summary"] = last["summary"].rstrip() + "\n\n" + report
    rooms[-1] = last  # type: ignore[assignment]

    area_out = dict(area_ctx)
    area_out["rooms"] = rooms
    area_out["room_quality_attempt"] = 0
    area_out["pending_revision"] = False
    area_out["quality_feedback"] = ""
    _trace(
        "node_output",
        node=NODE_QUALITY_GATE,
        action="accept",
        attempted_revision=attempt > 0,
    )
    return {"area": area_out}


def iterator_node(state: AreaState) -> dict:
    """Advance `current_room_index` after a room passes the quality gate (no LLM)."""
    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    room_index = int(area_ctx.get("current_room_index") or 0)
    print(
        f"--- ITERATOR: finished catalog slot {room_index + 1}/{len(catalog)}; "
        f"current_room_index {room_index} -> {room_index + 1} ---"
    )
    area_out = dict(area_ctx)
    area_out["current_room_index"] = room_index + 1
    area_out["room_quality_attempt"] = 0
    area_out["pending_revision"] = False
    area_out["quality_feedback"] = ""
    _trace(
        "node_output",
        node=NODE_ITERATOR,
        current_room_index=room_index,
        next_room_index=room_index + 1,
        total_rooms=len(catalog),
    )
    return {"area": area_out}


def route_after_designer(state: AreaState) -> Literal["sprite_consult", "quality_gate"]:
    sprite_ctx = _sprite(state)
    if (sprite_ctx.get("consult_query") or "").strip():
        _trace(
            "route_decision",
            route=ROUTE_AFTER_DESIGNER,
            next_node=NODE_SPRITE_CONSULT,
        )
        return NODE_SPRITE_CONSULT
    _trace(
        "route_decision",
        route=ROUTE_AFTER_DESIGNER,
        next_node=NODE_QUALITY_GATE,
    )
    return NODE_QUALITY_GATE


def route_after_quality_gate(state: AreaState) -> Literal["designer", "iterator"]:
    area_ctx = _area(state)
    if area_ctx.get("pending_revision"):
        _trace(
            "route_decision",
            route=ROUTE_AFTER_QUALITY_GATE,
            next_node=NODE_DESIGNER,
        )
        return NODE_DESIGNER
    _trace(
        "route_decision",
        route=ROUTE_AFTER_QUALITY_GATE,
        next_node=NODE_ITERATOR,
    )
    return NODE_ITERATOR


def route_after_iterator(state: AreaState) -> Literal["designer", "__end__"]:
    area_ctx = _area(state)
    catalog = area_ctx.get("room_catalog") or []
    catalog_index = int(area_ctx.get("current_room_index") or 0)
    if catalog_index < len(catalog):
        _trace(
            "route_decision",
            route=ROUTE_AFTER_ITERATOR,
            next_node=NODE_DESIGNER,
            next_room_index=catalog_index,
        )
        return NODE_DESIGNER
    _trace(
        "route_decision",
        route=ROUTE_AFTER_ITERATOR,
        next_node=ROUTE_TARGET_END,
        next_room_index=catalog_index,
    )
    return END


def compile_graph():
    workflow = StateGraph(AreaState)
    workflow.add_node(NODE_MASTER_STRATEGIST, master_strategist_node)
    workflow.add_node(NODE_SPRITE_LOAD, sprite_load_node)
    workflow.add_node(NODE_SPRITE_EXPERT_HANDBOOK, sprite_expert_handbook_node)
    workflow.add_node(NODE_AREA_ORCHESTRATOR, area_orchestrator_node)
    workflow.add_node(NODE_ARCHITECT, architect_node)
    workflow.add_node(NODE_DESIGNER, designer_node)
    workflow.add_node(NODE_SPRITE_CONSULT, sprite_consult_node)
    workflow.add_node(NODE_QUALITY_GATE, quality_gate_node)
    workflow.add_node(NODE_ITERATOR, iterator_node)

    workflow.add_edge(START, NODE_MASTER_STRATEGIST)
    workflow.add_edge(NODE_MASTER_STRATEGIST, NODE_SPRITE_LOAD)
    workflow.add_edge(NODE_SPRITE_LOAD, NODE_SPRITE_EXPERT_HANDBOOK)
    workflow.add_edge(NODE_SPRITE_EXPERT_HANDBOOK, NODE_AREA_ORCHESTRATOR)
    workflow.add_edge(NODE_AREA_ORCHESTRATOR, NODE_ARCHITECT)
    workflow.add_edge(NODE_ARCHITECT, NODE_DESIGNER)
    workflow.add_conditional_edges(NODE_DESIGNER, route_after_designer)
    workflow.add_edge(NODE_SPRITE_CONSULT, NODE_QUALITY_GATE)
    workflow.add_conditional_edges(NODE_QUALITY_GATE, route_after_quality_gate)
    workflow.add_conditional_edges(NODE_ITERATOR, route_after_iterator)

    return workflow.compile(checkpointer=MemorySaver())


def _summary_for_briefs_export(summary: str) -> str:
    """
    Strip pipeline-only appendices (sprite consult, quality report) from stored room text.
    State still holds the full summary for debugging; the markdown file stays implementation-focused.
    """
    stripped = summary
    for token in (EXPORT_STRIP_PREFIX_SPRITE_CONSULT, EXPORT_STRIP_PREFIX_QUALITY):
        cut = stripped.find(token)
        if cut != -1:
            stripped = stripped[:cut]
    return stripped.rstrip()


def write_briefs_markdown(path: Path, state_snapshot: AreaState) -> None:
    area_ctx = _area(state_snapshot)
    lines: List[str] = []
    for room_plan in area_ctx.get("rooms") or []:
        if lines:
            lines.append("")
        lines.append(f"### {room_plan['room_key']} `[{room_plan['playthrough_order']}]`")
        lines.append("")
        lines.append(_summary_for_briefs_export(room_plan["summary"]))
        lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    global _TRACE_LOG_PATH, _FLOW_LOG_PATH
    catalog_path = _resolve_project_path(ROOM_CATALOG_MASTER_FILE)
    guide_path = _resolve_project_path(DESIGN_GUIDE_FILE)

    if TRACE_ENABLED:
        logs_dir = PROJECT_ROOT / TRACE_DIRNAME
        logs_dir.mkdir(parents=True, exist_ok=True)
        log_file_timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        _TRACE_LOG_PATH = logs_dir / f"graph_run_{log_file_timestamp}.md"
        _FLOW_LOG_PATH = logs_dir / f"graph_flow_{log_file_timestamp}.md"
        _TRACE_LOG_PATH.write_text(
            "\n".join(
                [
                    "# Graph run log",
                    "",
                    "Human-readable step log for code actions and LLM calls.",
                    "",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        _FLOW_LOG_PATH.write_text(
            "\n".join(
                [
                    "# Graph flow log",
                    "",
                    "Minimal timeline: routing + node_done. **LLM** lines = that graph node calling "
                    "Anthropic Messages (same shared model for all generation steps — not two LangGraph nodes).",
                    "",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"🧾 Markdown run log: {_TRACE_LOG_PATH}")
        print(f"🧭 Flow log: {_FLOW_LOG_PATH}")

    design_guide = load_text(guide_path)

    catalog_md = load_text(catalog_path)
    catalog = parse_room_catalog_markdown(catalog_md)
    if not catalog:
        raise SystemExit(f"No rooms parsed from {catalog_path}. Check ### headings.")

    if MAX_ROOMS > 0:
        catalog = catalog[:MAX_ROOMS]
        print(f"MAX_ROOMS={MAX_ROOMS}: using first {MAX_ROOMS} rooms\n")

    compiled_graph = compile_graph()

    thread_slug = Path(ROOM_CATALOG_MASTER_FILE).stem[:24]
    thread_id = f"{thread_slug}_run_01"
    config = {"configurable": {"thread_id": thread_id}}
    _trace(
        "run_start",
        thread_id=thread_id,
        max_rooms=MAX_ROOMS,
        catalog_file=catalog_path.name,
        guide_file=guide_path.name,
        parsed_rooms=len(catalog),
    )

    initial: AreaState = AreaState(
        master=MasterContext(
            design_guide=design_guide,
            master_strategic_memo="",
            area_bridge_directives="",
        ),
        area=AreaContext(
            area_name=AREA_DISPLAY_NAME,
            room_catalog=catalog,
            rooms=[],
            current_room_index=0,
            architect_notes="",
            room_quality_attempt=0,
            pending_revision=False,
            quality_feedback="",
            feedback=None,
        ),
        sprite=SpriteContext(
            manifest_full="",
            expert_handbook="",
            consult_query="",
        ),
    )

    print(f"✅ Parsed {len(catalog)} rooms from {catalog_path.name}. Streaming graph…\n")
    for event in compiled_graph.stream(initial, config):
        for node_name in event.keys():
            print(f"  node done: {node_name}")
            _trace("node_done", node=node_name)

    state_snapshot = compiled_graph.get_state(config)
    values = getattr(state_snapshot, "values", state_snapshot)
    if isinstance(values, dict):
        write_briefs_markdown(PROJECT_ROOT / "generated_room_briefs.md", values)
        print(f"\n✅ Wrote {PROJECT_ROOT / 'generated_room_briefs.md'}")
        _trace(
            "run_complete",
            output_file=str(PROJECT_ROOT / "generated_room_briefs.md"),
            rooms_written=len((_area(values).get("rooms") or [])),
        )


if __name__ == "__main__":
    main()

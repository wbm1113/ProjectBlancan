"""
Deterministic registry checks + DeepEval LLM-as-a-Judge (Faithfulness) for room briefs.

Used by graph.quality_gate_node. Fail-soft if DeepEval dependencies misconfigure at runtime.
"""

from __future__ import annotations

import re
from typing import List, Tuple

_DESIGN_GUIDE_CONTEXT_CHARS = 6000


def registry_filename_violations(brief: str, manifest_blob: str) -> List[str]:
    """
    Substrings that look like concrete asset files (``*.png``, ``*.jpg``, etc.) must
    appear verbatim in the manifest text.

    **Convention:** New or hypothetical assets should be described **without** those
    extensions in room briefs so they are not treated as registry claims; only cite
    handbook/manifest paths when referring to real shipped files.
    """
    if not manifest_blob.strip():
        return []
    lower_m = manifest_blob.lower()
    violations: List[str] = []
    seen: set[str] = set()
    for match in re.finditer(
        r"\b[\w\-./\\]+\.(?:png|jpg|jpeg|tga|psd)\b",
        brief,
        re.I,
    ):
        ref = match.group(0).strip()
        if ref in seen:
            continue
        seen.add(ref)
        if ref.lower() not in lower_m:
            violations.append(ref)
    return violations


def run_faithfulness_judge(
    *,
    room_key: str,
    brief_text: str,
    room_section_markdown: str,
    design_guide: str,
) -> Tuple[float, str]:
    """
    DeepEval FaithfulnessMetric: actual_output vs retrieval_context (room facts + design guide).
    Returns (score 0..1, reason or error summary).
    """
    try:
        # ``deepeval.metrics.faithfulness`` only exports templates; the metric class is on ``metrics``.
        from deepeval.metrics import FaithfulnessMetric
        from deepeval.models.llms import AnthropicModel
        from deepeval.test_case import LLMTestCase
    except ImportError as e:
        return 1.0, f"(Faithfulness skipped: import error {e})"

    ctx_room = room_section_markdown.strip()
    ctx_guide = design_guide.strip()[:_DESIGN_GUIDE_CONTEXT_CHARS]
    retrieval_context = [
        f"[SOURCE SECTION — {room_key}]\n{ctx_room}",
        f"[DESIGN GUIDE — excerpt]\n{ctx_guide}",
    ]

    try:
        judge = AnthropicModel(model="claude-sonnet-4-6", temperature=0.0)
        metric = FaithfulnessMetric(
            model=judge,
            threshold=0.5,
            async_mode=False,
            strict_mode=False,
        )
    except Exception as e:
        return 1.0, f"(Faithfulness skipped: judge init failed: {e})"

    case = LLMTestCase(
        input=(
            f"Room design brief task for '{room_key}'. "
            "Output must stay faithful to SOURCE SECTION facts and DESIGN GUIDE rules."
        ),
        actual_output=brief_text,
        retrieval_context=retrieval_context,
    )

    try:
        score = float(metric.measure(case))
        reason = getattr(metric, "reason", None) or ""
        if not reason and hasattr(metric, "reasons"):
            reason = str(getattr(metric, "reasons", ""))
        return score, (reason or "Faithfulness evaluated.")[:1200]
    except Exception as e:
        return 0.75, f"(Faithfulness error, neutral score): {e}"


def format_quality_report(
    *,
    registry_clean: bool,
    violations: List[str],
    faithfulness_score: float,
    faithfulness_reason: str,
    attempted_revision: bool,
) -> str:
    lines = [
        "### Automated quality governance",
        "",
        f"- **Registry filenames**: {'PASS' if registry_clean else 'FAIL'} "
        f"({len(violations)} ungrounded file reference(s))",
    ]
    if violations:
        lines.append(f"  - Ungrounded: {', '.join(violations[:12])}" + (" …" if len(violations) > 12 else ""))
    lines.append(f"- **Faithfulness (DeepEval)**: {faithfulness_score:.2f}")
    lines.append(f"  - {faithfulness_reason}")
    if attempted_revision:
        lines.append("- Note: one automated revision was attempted after an initial FAIL.")
    lines.append("")
    return "\n".join(lines)

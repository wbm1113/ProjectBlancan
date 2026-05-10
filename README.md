# Project Blancan

Project Blancan is a content-generation pipeline for producing room design briefs for *Tunnels* (currently focused on the **Undergrowth** area).  
It uses a staged LangGraph workflow with quality governance to turn design inputs into validated design artifacts.

## Architecture Diagram

<img width="1070" height="843" alt="image" src="https://github.com/user-attachments/assets/83081ee2-fab9-4231-87cd-bdcb08695f10" />

https://miro.com/app/board/uXjVHZT4zFY=/

## Why this project

This repo is an example of practical AI orchestration for game design workflows:
- Structured multi-agent graph architecture
- Context-isolated state management across design, area, and asset contexts
- Automated quality checks before publishing output
- Deterministic audit trail with logs for traceability

## What it does

- Parses room catalog data from `undergrowth_master_plans.md`
- Applies area and master design guidance from `master_design_plans.md`
- Generates per-room briefs into `generated_room_briefs.md`
- Runs automated quality governance (registry checks + faithfulness scoring)
- Produces human-readable run logs in `logs/`

## Architecture at a glance

Core pipeline lives in `graph.py` and includes these key nodes:
- `master_strategist`
- `sprite_load`
- `sprite_expert_handbook`
- `area_orchestrator`
- `architect`
- `designer`
- `sprite_consult`
- `quality_gate`
- `iterator`

Supporting quality logic is implemented in `quality_governance.py`.

## Tech stack

- Python
- LangGraph
- Claude
- DeepEval
- python-dotenv

See `requirements.txt` for installable dependencies.

## Performance Metrics & Benchmarks

Cost Efficiency: Generated 33 high-complexity room briefs for ~$0.09/unit (total cost under $3.00).

Quality Assurance: 100% pass rate on "Registry Fidelity" checks via the quality_gate node.

Sample Output: See generated_room_briefs.md for the full production run.

## Getting started

### 1) Set up a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\pip install -r requirements.txt
```

### 2) Configure environment variables

Create a `.env` file in the repo root and provide at least:
- `ANTHROPIC_API_KEY`

### 3) Run the pipeline

```powershell
.\run.ps1
```

Output is written to:
- `generated_room_briefs.md`
- `logs/graph_run_*.md`
- `logs/graph_flow_*.md`

## Project artifacts

- `generated_room_briefs.md` - generated room briefs
- `master_design_plans.md` - global design intent and constraints
- `undergrowth_master_plans.md` - source room catalog and sequencing
- `graph.py` - orchestration and export flow
- `quality_governance.py` - automated quality checks
- `test_infra.py` - infrastructure checks (API + SQL connectivity)

## Further Improvements

Graph Pruning: Identified potential for node consolidation; the area_orchestrator and architect roles, while distinct in theory, can be collapsed into a single Hierarchical Planning Node to reduce latency and token overhead.

Constraint Tuning: Future iterations could include a "State-Aware Skip Logic" for standardized rooms (e.g., Save Rooms) to bypass redundant generation cycles and preserve design consistency.

Multimodal Expansion: Integration of a Vision Node to perform real-time "Asset Fit" checks, automatically triggering DALL-E 3 or Stable Diffusion when the sprite_consult node identifies a registry gap.

Deterministic Context Prefixting: Identifying opportunities to re-engineer the data injection sequence by moving the high-volume sprite manifest to an immutable prompt prefix. This would enable provider-level KV-caching (e.g., Anthropic Prompt Caching), potentially reducing recurring input costs by up to 90% and significantly lowering p99 latency for high-frequency asset validation cycles. 

## License

This project is open-sourced under the MIT license, with design IP protected under Creative Commons. See LICENSE for details.

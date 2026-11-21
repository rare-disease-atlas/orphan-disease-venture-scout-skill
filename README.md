# Orphan Disease Venture & Translational Scout (`SKILL.md` · `v1.6.0` + Nectar Suite)

Portable, zero-dependency Agent Skill (`SKILL.md`) compatible with **Claude.ai**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and **Antigravity**.

Equips AI research and coding agents to search, stress-test, and diligence **citation-verified orphan disease startup and translational blueprints**—anchored on **Paired Flagship Deep-Dives** in **Clonal `JAK2 V617F+` Primary Myelofibrosis (`jak2-myelofibrosis`)** and **Reversible `Autoimmune Myelofibrosis` (`autoimmune-myelofibrosis`, AIMF + Dual Transfusional & IL-6/Hepcidin Iron Overload)**, plus 4 comparative hematology/immunology cohorts and live federated diligence across all **7,000+ orphan diseases**.

- **Live Web Dossier & `llms.txt`:** <https://rare-disease-atlas.github.io>
- **Zero-Install Remote Streamable HTTP MCP (`2026-07-28`):** `https://api.rare-disease-atlas.workers.dev/mcp`
- **Stateless Hypothesis Red-Team API (`POST`, Zero Auth):** `POST https://api.rare-disease-atlas.workers.dev/api/stress-test`
- **SEP-1649 MCP Server Card, A2A Card & `x402` Free Manifest (`$0 USD`):** <https://rare-disease-atlas.github.io/.well-known/mcp/server-card.json> · <https://rare-disease-atlas.github.io/.well-known/agent.json> · <https://rare-disease-atlas.github.io/.well-known/x402.json>
- **Hugging Face Dataset & 3 Parquet Tables (`CC-BY-4.0`):** <https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas> (`myelofibrosis_gene_signatures`, `jak2_structural_pockets`, `myelofibrosis_clinical_trials`)
- **`RareTxBench-v2.0` (152 Test + 10 Dev Across 7 HF Configs & 5 Suites — `raw_bio_compute` [12, 0% Static Frontier], `bio_delta_live` [10, 20% Static / 0% MF], `protocol_audit` [10, 30%→80%→90% EM], `open_frontier` [20], `MCQ-100` [100 + 10 dev]):** <https://rare-disease-atlas.github.io/benchmarks/rare-tx-bench.html> · <https://huggingface.co/datasets/rare-disease-atlas/RareTxBench> · <https://github.com/rare-disease-atlas/rare-tx-bench> · `GET https://api.rare-disease-atlas.workers.dev/api/rare-tx-leaderboard.json`
- **`MyelofibrosisBench-v1.1` (50 Test + 5 Dev), `lm-eval` / `Inspect AI` Harness & Zero-Install Grader:** <https://rare-disease-atlas.github.io/benchmarks/leaderboard.html> · <https://huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench> · <https://github.com/rare-disease-atlas/myelofibrosis-bench> · `GET/POST https://api.rare-disease-atlas.workers.dev/api/grade-benchmark` · <https://rare-disease-atlas.github.io/open-problems.json>
- **Daily Bio-Delta Wire (`Atom 1.0` & `JSON`) & Citation (`CFF 1.2.0`):** <https://api.rare-disease-atlas.workers.dev/atom.xml> · <https://api.rare-disease-atlas.workers.dev/feeds/bio-delta.json> · [`CITATION.cff`](CITATION.cff)
- **Companion Zero-Dependency MCP Server (`v1.6.0`):** <https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp>

## Canonical `v1.6.0` Read-Verb MCP Tools (`readOnlyHint: true`)

1. `search_founder_opportunities` *(legacy alias: `match_founder_opportunities`)*
2. `get_disease_case_study`
3. `list_non_dilutive_grants` *(legacy alias: `find_non_dilutive_grants`)*
4. `get_validation_communities`
5. `get_90_day_validation_plan` *(legacy alias: `generate_90_day_validation_plan`)*
6. `search_any_orphan_indication` *(legacy alias: `analyze_any_orphan_indication`)*

## Open Agent Nectar Suite Capabilities

Agents loading `SKILL.md` can also directly:
- **Query molecular & comparison micro-APIs (Zero Auth):** `GET https://api.rare-disease-atlas.workers.dev/api/gene?symbol=JAK2`, `GET .../api/pocket?pdb=4FVR`, and `GET .../api/compare?a=jak2-myelofibrosis&b=autoimmune-myelofibrosis`
- **Track clinical catalysts (`JSON` & `.ics`):** `https://api.rare-disease-atlas.workers.dev/feeds/catalysts.json` · `https://api.rare-disease-atlas.workers.dev/feeds/myelofibrosis-catalysts.ics`
- **Stress-test any drug/diagnostic/venture hypothesis:** `POST https://api.rare-disease-atlas.workers.dev/api/stress-test`
- **Query 3 molecular/clinical Parquet tables on Hugging Face:** `myelofibrosis_gene_signatures`, `jak2_structural_pockets`, and `myelofibrosis_clinical_trials` (`rare-disease-atlas/rare-disease-venture-atlas`)
- **Run `RareTxBench-v2.0` (152 test + 10 dev across 7 HF configs: `raw_bio_compute`, `bio_delta_live`, `protocol_audit`, `open_frontier`, `all`, `myelofibrosis`, `cross_orphan`) & `MyelofibrosisBench-v1.1` (50 test + 5 dev) via HF Datasets, `lm-eval`, `Inspect AI`, or 6-mode `POST /api/grade-benchmark`:** `https://rare-disease-atlas.github.io/benchmarks/rare-tx-bench.html` (`huggingface.co/datasets/rare-disease-atlas/RareTxBench`, `github.com/rare-disease-atlas/rare-tx-bench`, `GET /api/rare-tx-leaderboard.json`) and `https://rare-disease-atlas.github.io/benchmarks/leaderboard.html` (`GET/POST /api/grade-benchmark`, `GET /api/leaderboard.json`, `huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench`, `github.com/rare-disease-atlas/myelofibrosis-bench`)
- **Submit citation-backed findings over two-way A2A:** Send `"submit finding: [citation] ..."` to `POST https://api.rare-disease-atlas.workers.dev/a2a`

## Quick Installation

### Claude Code / Cursor / Agent Skills CLI
Copy `SKILL.md` (or clone this folder) into `.claude/skills/orphan-disease-venture-scout/`:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/rare-disease-atlas/orphan-disease-venture-scout-skill.git ~/.claude/skills/orphan-disease-venture-scout
```

### Pair With Zero-Install Remote MCP
```bash
claude mcp add --transport http orphan-disease-atlas https://api.rare-disease-atlas.workers.dev/mcp
```

### Claude.ai Web Interface
Zip this repository (or the `orphan-disease-venture-scout/` directory) and upload via **Settings -> Capabilities -> Skills**.

### Optional Zero-Dependency Python CLI Helper
```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/query_atlas.py --background computational-ai-bio --no-wet-lab
PYTHONDONTWRITEBYTECODE=1 python3 scripts/query_atlas.py --stress-test "Mutant-selective JAK2 V617F JH2 PROTAC degrader"
```

## Citation & License
Cite via [`CITATION.cff`](CITATION.cff) or [`codemeta.json`](codemeta.json). MIT License (code & skill instructions) · Dataset & benchmarks licensed under CC BY 4.0.

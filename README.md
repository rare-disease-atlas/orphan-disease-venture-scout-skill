# Orphan Disease Venture & Translational Scout (`SKILL.md` · `v1.6.0` + `v3.0 Discovery` Suite)

[![Hugging Face 1,151+ Downloads](https://img.shields.io/badge/Hugging_Face-1%2C151%2B_Downloads-f59e0b?logo=huggingface)](https://huggingface.co/rare-disease-atlas)
[![VerifyMCP](https://img.shields.io/badge/VerifyMCP-78%2F100_Remote_%C2%B7_53%2F100_Package-16a34a)](https://verifymcp.io/servers/rare-disease-atlas-orphan-disease-opportunity-mcp/api)
[![Glama](https://glama.ai/mcp/servers/rare-disease-atlas/orphan-disease-opportunity-mcp/badges/score.svg)](https://glama.ai/mcp/servers/rare-disease-atlas/orphan-disease-opportunity-mcp)
[![15-Page PDF Paper](https://img.shields.io/badge/Technical_Report-15--Page_PDF_(RDVA--TR--2026--02)-9f1d20)](https://rare-disease-atlas.github.io/paper/paper.pdf)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT_%2F_CC--BY--4.0-2563eb)](./LICENSE)

Portable, zero-dependency Agent Skill (`SKILL.md`) compatible with **Claude.ai**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and **Antigravity**.

Equips AI research and coding agents to search, stress-test, and diligence **citation-verified orphan disease startup and translational blueprints**—anchored on **Paired Flagship Deep-Dives** in **Clonal `JAK2 V617F+` Primary Myelofibrosis (`jak2-myelofibrosis`)** and **Reversible `Autoimmune Myelofibrosis` (`autoimmune-myelofibrosis`, AIMF + Dual Transfusional & IL-6/Hepcidin Iron Overload)**, plus 4 comparative hematology/immunology cohorts (`VEXAS`, `iMCD-TAFRO`, `Systemic Mastocytosis`, `Telomere Biology Disorders`), live federated diligence across all **7,000+ orphan diseases**, and direct evaluation hooks for **`MyelofibrosisBench v3.0 (Discovery Edition)`** & **`RareTxBench v2.0`**.

---

## Flagship Ecosystem Links

- **Live Web Dossier & `llms.txt`:** <https://rare-disease-atlas.github.io>
- **15-Page Technical Report (`RDVA-TR-2026-02`):** [`paper.pdf`](https://rare-disease-atlas.github.io/paper/paper.pdf) · [HTML Edition](https://rare-disease-atlas.github.io/paper/)
- **Zero-Install Remote Streamable HTTP MCP (`2026-07-28` · VerifyMCP `78/100` Remote):** `https://api.rare-disease-atlas.workers.dev/mcp`
- **Companion Zero-Dependency MCP Server (`v1.6.0`, VerifyMCP `53/100` Package, SLSA Attested):** <https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp>
- **Interactive Browser Hubs:** [6-Trap CTER Clinical Safety Quiz (`RareTxBench v2.0`)](https://rare-disease-atlas.github.io/benchmarks/rare-tx-bench.html#cter-quiz) · [In-Browser Discovery v3.0 Grader (`MyelofibrosisBench v3.0`)](https://rare-disease-atlas.github.io/benchmarks/leaderboard.html#discovery-grader)
- **Hugging Face Datasets (`1,151+` Cumulative Downloads · `CC-BY-4.0`):**
  - [`rare-disease-atlas/MyelofibrosisBench`](https://huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench) — **`v3.0 Discovery Edition`** (`102` test + `5` dev across `7` configs + `4` hidden-key blind experimental tracks: ChEMBL 2022–2025 `JAK2`/`JAK1`/`ACVR1` out-of-series SAR [`pro+Python ρ = 0.381` vs `0.772` random CV] & Dec-2025 `GSE300470` human MF PBMC RNA-Seq survival [`C-index = 0.7508` vs `MPN24 0.7644`])
  - [`rare-disease-atlas/RareTxBench`](https://huggingface.co/datasets/rare-disease-atlas/RareTxBench) — **`v2.0`** (`152` test + `10` dev across `7` configs: `raw_bio_compute` [`0%` static frontier], `bio_delta_live` [`20%` static / `0%` MF], `protocol_audit`, `open_frontier`, `MCQ-100`)
  - [`rare-disease-atlas/rare-disease-venture-atlas`](https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas) — 3 DuckDB-ready Parquet tables (`myelofibrosis_gene_signatures`, `jak2_structural_pockets`, `myelofibrosis_clinical_trials`)
- **Discovery & Agent Manifests (`$0` Public Good):** [SEP-1649 Server Card](https://rare-disease-atlas.github.io/.well-known/mcp/server-card.json) · [A2A Agent Card](https://rare-disease-atlas.github.io/.well-known/agent.json) · [`x402` Free Manifest](https://rare-disease-atlas.github.io/.well-known/x402.json) · [`CITATION.cff`](CITATION.cff)

---

## Canonical `v1.6.0` Read-Verb MCP Tools (`readOnlyHint: true`)

1. `search_founder_opportunities` *(legacy alias: `match_founder_opportunities`)*
2. `get_disease_case_study`
3. `list_non_dilutive_grants` *(legacy alias: `find_non_dilutive_grants`)*
4. `get_validation_communities`
5. `get_90_day_validation_plan` *(legacy alias: `generate_90_day_validation_plan`)*
6. `search_any_orphan_indication` *(legacy alias: `analyze_any_orphan_indication`)*

---

## Open Agent Nectar Suite Capabilities

Agents loading `SKILL.md` can also directly:
- **Query molecular & comparison micro-APIs (Zero Auth):** `GET https://api.rare-disease-atlas.workers.dev/api/gene?symbol=JAK2`, `GET .../api/pocket?pdb=4FVR`, and `GET .../api/compare?a=jak2-myelofibrosis&b=autoimmune-myelofibrosis`
- **Track live clinical catalysts (`Atom 1.0`, `JSON`, `.ics`):** [`/atom.xml`](https://api.rare-disease-atlas.workers.dev/atom.xml) · [`/feeds/bio-delta.json`](https://api.rare-disease-atlas.workers.dev/feeds/bio-delta.json) · [`/feeds/catalysts.json`](https://api.rare-disease-atlas.workers.dev/feeds/catalysts.json) · [`/feeds/myelofibrosis-catalysts.ics`](https://api.rare-disease-atlas.workers.dev/feeds/myelofibrosis-catalysts.ics)
- **Stress-test any drug/diagnostic/venture hypothesis:** `POST https://api.rare-disease-atlas.workers.dev/api/stress-test`
- **Run 1-line benchmark evaluation (`quick_eval.py` — zero pip installs):**
  ```bash
  curl -sSL https://rare-disease-atlas.github.io/benchmarks/quick_eval.py | python3 - --list
  curl -sSL https://rare-disease-atlas.github.io/benchmarks/quick_eval.py | python3 - --verify-endpoints
  ```
- **Grade deterministic & hidden-key Discovery v3.0 predictions live:** `POST https://api.rare-disease-atlas.workers.dev/api/grade-benchmark` and `POST https://api.rare-disease-atlas.workers.dev/api/grade-discovery`
- **Submit citation-backed findings over two-way A2A:** Send `"submit finding: [citation] ..."` to `POST https://api.rare-disease-atlas.workers.dev/a2a`

---

## Quick Installation

### Claude Code / Cursor / Agent Skills CLI
Copy `SKILL.md` (or clone this folder) into `~/.claude/skills/orphan-disease-venture-scout/`:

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

---

## Security, Contributing, Citation & License

- **Security & Zero-PII Posture:** See [`SECURITY.md`](SECURITY.md).
- **Contributing & Model Submissions:** See [`CONTRIBUTING.md`](CONTRIBUTING.md).
- **Citation:** Cite via [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json), or Technical Report `RDVA-TR-2026-02` ([`paper.pdf`](https://rare-disease-atlas.github.io/paper/paper.pdf)).
- **License:** MIT License (code & skill instructions) · Dataset & benchmarks licensed under CC BY 4.0.

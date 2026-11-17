# Orphan Disease Venture & Translational Scout (`SKILL.md` · `v1.6.0`)

Portable, zero-dependency Agent Skill (`SKILL.md`) compatible with **Claude.ai**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and **Antigravity**.

Equips AI research and coding agents to search and diligence **citation-verified orphan disease startup and translational blueprints**—anchored on **Paired Flagship Deep-Dives** in **Clonal `JAK2 V617F+` Primary Myelofibrosis (`jak2-myelofibrosis`)** and **Reversible `Autoimmune Myelofibrosis` (`autoimmune-myelofibrosis`, AIMF + Dual Transfusional & IL-6/Hepcidin Iron Overload)**, plus 4 comparative hematology/immunology cohorts and live federated diligence across all **7,000+ orphan diseases**.

- **Live Web Dossier & `llms.txt`:** <https://rare-disease-atlas.github.io>
- **Zero-Install Remote Streamable HTTP MCP (`2026-07-28`):** `https://api.rare-disease-atlas.workers.dev/mcp`
- **SEP-1649 MCP Server Card & A2A Agent Card (`v1.6.0`):** <https://rare-disease-atlas.github.io/.well-known/mcp/server-card.json> · <https://rare-disease-atlas.github.io/.well-known/agent.json>
- **Hugging Face Dataset (`CC-BY-4.0`, `v1.6.0`):** <https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas>
- **Companion Zero-Dependency MCP Server (`v1.6.0`):** <https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp>

## Canonical `v1.6.0` Read-Verb MCP Tools (`readOnlyHint: true`)

1. `search_founder_opportunities` *(legacy alias: `match_founder_opportunities`)*
2. `get_disease_case_study`
3. `list_non_dilutive_grants` *(legacy alias: `find_non_dilutive_grants`)*
4. `get_validation_communities`
5. `get_90_day_validation_plan` *(legacy alias: `generate_90_day_validation_plan`)*
6. `search_any_orphan_indication` *(legacy alias: `analyze_any_orphan_indication`)*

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
```

## License
MIT License (code & skill instructions) · Dataset licensed under CC BY 4.0.

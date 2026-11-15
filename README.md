# Orphan Disease Venture & Translational Scout (`SKILL.md`)

Portable, zero-dependency Agent Skill (`SKILL.md`) compatible with **Claude.ai**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and **Antigravity**.

Equips AI research and coding agents to match technical founders, computational biologists, MPH/epidemiology builders, and biotech investors with **citation-verified orphan disease startup and translational blueprints**—starting with paired Flagship Deep-Dives in **Clonal `JAK2 V617F+` Myelofibrosis** and **Autoimmune Myelofibrosis (AIMF) + The Lupus/Iron/Hepcidin Axis**.

- **Live Web Dossier & `llms.txt`:** <https://rare-disease-atlas.github.io>
- **Hugging Face Dataset (`CC-BY-4.0`):** <https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas>
- **Companion Zero-Dependency MCP Server (`v1.3.0`):** <https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp>

## Quick Installation

### Claude Code / Cursor / Agent Skills CLI
Copy `SKILL.md` (or clone this folder) into `.claude/skills/orphan-disease-venture-scout/`:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/rare-disease-atlas/orphan-disease-venture-scout-skill.git ~/.claude/skills/orphan-disease-venture-scout
```

### Claude.ai Web Interface
Zip this repository (or the `orphan-disease-venture-scout/` directory) and upload via **Settings -> Capabilities -> Skills**.

### Optional Zero-Dependency Python CLI Helper
```bash
python3 scripts/query_atlas.py --background computational-ai-bio --no-wet-lab
```

## License
MIT License (code & skill instructions) · Dataset licensed under CC BY 4.0.

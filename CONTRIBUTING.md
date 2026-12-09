# Contributing to `orphan-disease-venture-scout-skill`

We welcome contributions from computational biologists, hematology/rare-disease researchers, biotech founders, and AI agent engineers.

## Ways to Contribute

1. **Submit Model & Agent Benchmark Runs (`MyelofibrosisBench v3.0` & `RareTxBench v2.0`):**
   - Run the zero-pip quickstart CLI (`quick_eval.py`) or grade hidden-key Discovery v3.0 predictions directly in the browser or via `POST https://api.rare-disease-atlas.workers.dev/api/grade-discovery`:
     ```bash
     curl -sSL https://rare-disease-atlas.github.io/benchmarks/quick_eval.py | python3 - --list
     ```
   - Open a submission on [MyelofibrosisBench HF Discussions](https://huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench/discussions) or [RareTxBench HF Discussions](https://huggingface.co/datasets/rare-disease-atlas/RareTxBench/discussions) with your model identifier, tool configuration, and grader scorecard.
2. **Propose Primary-Literature Updates & New Orphan Indications:**
   - Every biological, clinical, or regulatory claim MUST cite verifiable primary identifiers: **`NCT`** (`ClinicalTrials.gov`), **`PMID`** (`PubMed`), **`GEO`** (`GSE*`), **`PDB`** (`RCSB`), **`ChEMBL`**, or **`ORPHA`** codes.
   - Maintain clear clinical boundaries between **Clonal `JAK2 V617F+` Primary Myelofibrosis** and **Reversible Autoimmune Myelofibrosis (`AIMF`)**.
3. **Improve Agent Skill Interoperability:**
   - Keep `SKILL.md` portable across Claude Code, Cursor, Codex, Gemini CLI, and Antigravity with zero external package requirements.

## Local Verification Before Opening a PR

Run the zero-dependency CLI helper without writing `.pyc` artifacts:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/query_atlas.py --background computational-ai-bio --no-wet-lab
```

## Guardrails

- **Zero PII / Zero PHI:** Never commit patient-level protected health information, private credentials, or API tokens.
- **No Uncited Claims:** All translational claims, trial endpoints, and grant thresholds must link to primary public sources (`NCT`/`PMID`/`GEO`/FDA USPI).
- **Licensing:** Code and skill instructions are licensed under **MIT**; curated datasets and benchmarks are licensed under **CC-BY-4.0**.

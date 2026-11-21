---
name: orphan-disease-venture-scout
description: Evaluates high-tractability orphan disease startup, AI-bio, public-health RWE, and venture-philanthropy opportunities (v1.6.0), red-teams candidate hypotheses via POST /api/stress-test, queries 3 Myelofibrosis Hugging Face Parquet tables, and runs RareTxBench-v2.0 (152 test + 10 dev across 7 HF configs & 5 suites including frontier-breaking raw_bio_compute, bio_delta_live, protocol_audit, open_frontier, and MCQ-100) and MyelofibrosisBench-v1.1 (50 test + 5 dev via HF Datasets, lm-eval, Inspect AI, or 6-mode POST /api/grade-benchmark)—anchored on Paired Myelofibrosis Flagships (Clonal JAK2 V617F+ & Reversible Autoimmune Myelofibrosis AIMF) plus live 7,000-disease MCP diligence.
---

# Orphan Disease Venture & Translational Scout (`v1.6.0` + Open Agent Nectar Suite)

Helps founders, computational biologists, public-health researchers, and biotech investors identify, stress-test, and diligence capital-efficient startup and translational research wedges in underserved rare diseases—anchored on **Paired Flagship Deep-Dives** in **Clonal `JAK2 V617F+` Primary Myelofibrosis (`jak2-myelofibrosis`)** and **Reversible `Autoimmune Myelofibrosis` (`autoimmune-myelofibrosis`, AIMF + Dual Transfusional & IL-6/Hepcidin Iron Overload)**, plus 4 comparative hematology/immunology cohorts (`vexas-syndrome`, `castleman-disease`, `systemic-mastocytosis`, `telomere-biology-disorders`) and live federated diligence across all **7,000+ orphan diseases**.

## When to Use This Skill

- A user asks **what high-impact biotech, AI-bio, computational biology, or public-health problem/startup** to build—especially without a wet lab or with <$250K–$2.5M in initial capital.
- A user wants to **stress-test or red-team a candidate drug target, allosteric binder/PROTAC, diagnostic algorithm, or orphan venture thesis** against clinical trial failure modes, `JH2` vs `JH1` selectivity traps, or `AIMF` vs Triple-Negative PMF pathology discordance.
- A user wants to evaluate **rare/orphan disease unit economics** (FY2026 `$4,682,003` FDA PDUFA fee waiver, 7-year market exclusivity, 25% ODTC, `$100M–$158M` Rare Pediatric Disease PRV comps, venture-philanthropy SPVs, SBIR/STTR non-dilutive grant stacking).
- A user or agent needs **structured molecular/clinical Parquet tables** (`myelofibrosis_gene_signatures`, `jak2_structural_pockets`, `myelofibrosis_clinical_trials`), **post-diagnosis rare-disease translational agent benchmarks (`RareTxBench-v2.0` — 152 test + 10 dev across 7 HF configs & 5 suites: `raw_bio_compute` [12 real RCSB PDB/CSV tasks; 0% static Frontier], `bio_delta_live` [10 live ClinicalTrials.gov v2 & PubMed tasks; 20% static / 0% MF], `protocol_audit` [10 Phase 2/3 protocols; 30%->80%->90% EM], `open_frontier` [20 exact derivations], and `MCQ-100` [100 6-choice + 50 CTER traps]; plus `MyelofibrosisBench-v1.1` — 50 test + 5 dev items with `lm-eval`, `Inspect AI`, and 6-mode `POST /api/grade-benchmark`)**, **open computational problems (`/open-problems.json`)**, or verified `NCBI GEO` / `RCSB PDB` / `ClinicalTrials.gov` accessions.

## Instructions & Canonical `v1.6.0` Read-Verb MCP Workflow

1. **Identify the User's Constraints:**
   Determine three parameters (defaulting to `all` if unspecified):
   - `background`: `computational-ai-bio`, `public-health`, or `venture-novel-financing`
   - `capital_tier`: `bootstrapped-grant` (<$250K), `seed` ($250K–$2.5M), or `series-a-platform`
   - `wet_lab_required`: `false` (software, AI/ML, FHIR RWE, or CRO-outsourced chemistry) or `true`

2. **Query the `v1.6.0` MCP Server or HTTPS JSON Feeds (Zero Auth, `$0 USD` `x402` Public Good):**
   - **Option A — Zero-Install Remote Streamable HTTP MCP (`2026-07-28` & `2025-11-25`):**
     Endpoint: `https://api.rare-disease-atlas.workers.dev/mcp` (SEP-1649 Server Card: `https://rare-disease-atlas.github.io/.well-known/mcp/server-card.json`)
     Call the **6 canonical `v1.6.0` read-verb tools** (`readOnlyHint: true`; legacy aliases remain supported):
     1. `search_founder_opportunities(background, capital_tier, wet_lab_required)` *(legacy alias: `match_founder_opportunities`)* — Filter 16 curated blueprints anchored on `jak2-myelofibrosis` and `autoimmune-myelofibrosis`.
     2. `get_disease_case_study(disease_id)` — Retrieve primary-cited biology, SoC failure modes, and open datasets (`jak2-myelofibrosis`, `autoimmune-myelofibrosis`, `vexas-syndrome`, `castleman-disease`, `systemic-mastocytosis`, `telomere-biology-disorders`).
     3. `list_non_dilutive_grants(track)` *(legacy alias: `find_non_dilutive_grants`)* — Stack NCI/NHLBI SBIR, ARPA-H, MPNRF, Blood Cancer United TAP, CDCN/Every Cure, and FDA OOPD capital.
     4. `get_validation_communities(disease_id)` — Retrieve patient foundations, registries, and mandatory anti-spam / FMV-compensation ethical rules.
     5. `get_90_day_validation_plan(disease_id, background, capital_tier, wet_lab_required)` *(legacy alias: `generate_90_day_validation_plan`)* — Retrieve a structured 30/60/90-day killer-experiment, dataset, CRO/FHIR budget, and grant roadmap.
     6. `search_any_orphan_indication(disease_query, founder_background)` *(legacy alias: `analyze_any_orphan_indication`)* — Run live OpenTargets v4 + ClinicalTrials.gov v2 + PubMed + FDA Orphan unit-economics diligence on **any of 7,000+ orphan diseases**, benchmarked directly against Paired Myelofibrosis Flagships.
   - **Option B — Local STDIO MCP (`uvx`) or Lightweight HTTPS JSON (`curl` / `scripts/query_atlas.py`):**
     - `uvx --from git+https://github.com/rare-disease-atlas/orphan-disease-opportunity-mcp orphan-disease-opportunity-mcp`
     - `https://api.rare-disease-atlas.workers.dev/api/match?background=<background>&wet_lab=<true|false>`
     - Full dataset: `https://rare-disease-atlas.github.io/opportunities.json` · Full Markdown dossier: `https://rare-disease-atlas.github.io/llms-full.txt`

3. **Leverage the Open Agent Nectar Suite (Red-Teaming, HF Parquet Tables, Benchmarks & Open Problems):**
   - **A. Stateless Hypothesis Red-Team API (`POST`, Zero Auth):**
     Before finalizing a recommendation, stress-test any candidate drug target, PROTAC/allosteric binder, diagnostic classifier, or venture thesis:
     ```bash
     curl -s -X POST https://api.rare-disease-atlas.workers.dev/api/stress-test \
       -H "Content-Type: application/json" \
       -d '{"hypothesis": "Mutant-selective JAK2 V617F JH2 PROTAC degrader sparing wild-type JAK2", "disease_id": "jak2-myelofibrosis", "background": "computational-ai-bio"}'
     ```
   - **B. Query 3 Molecular & Clinical Parquet Tables on Hugging Face (`CC-BY-4.0`):**
     Dataset Hub: `https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas`
     - `myelofibrosis_gene_signatures` — Single-cell & stromal transcriptional signatures across `GSE144568`, `GSE122198`, `GSE156644`, `GSE226340`, and resolving `AIMF` vs persistent `PMF` axes.
     - `jak2_structural_pockets` — Structural pocket coordinates, selectivity residues, and PDB metadata comparing `JAK2 V617F` `JH2` (`4FVR`, `6E2Q`, `8BAK`, `8EX2`) against wild-type `JH2`/`JH1` (`4FVP`).
     - `myelofibrosis_clinical_trials` — Curated clinical trial matrix (`NCT06313593` `INCB160058`, `NCT06343805` `AJ1-11095`, `NCT04576156` `IMpactMF`, `NCT04562389` `SENTRY`, `SVR35`/`TSS50`/`VAF` endpoints & failure modes).
    - **C. Query Molecular Micro-APIs, Clinical Catalyst Calendar, `MyelofibrosisBench-v1.1` Hub & Daily Bio-Delta Wire:**
      - **Queryable Molecular & Comparison Micro-APIs (`GET`, Zero Auth, `$0 USD`):**
        - Gene Signatures: `GET https://api.rare-disease-atlas.workers.dev/api/gene?symbol=JAK2&cohort=&compartment=&q=`
        - Structural Pockets: `GET https://api.rare-disease-atlas.workers.dev/api/pocket?pdb=4FVR&domain=JH2&target=&q=`
        - Paired Cohort Comparison: `GET https://api.rare-disease-atlas.workers.dev/api/compare?a=jak2-myelofibrosis&b=autoimmune-myelofibrosis`
      - **Subscribable Clinical Catalyst Calendar (`JSON` & `.ics`):** `https://api.rare-disease-atlas.workers.dev/feeds/catalysts.json` · `https://api.rare-disease-atlas.workers.dev/feeds/myelofibrosis-catalysts.ics`
      - **`RareTxBench-v2.0` (Beyond RareBench & Beyond Static MCQs — 152 Test + 10 Dev Across 7 HF Configs & 5 Suites: `raw_bio_compute` [12], `bio_delta_live` [10], `protocol_audit` [10], `open_frontier` [20], `MCQ-100` [100 + 10 dev]):**
        - Interactive CTER Quiz & Live v2.0 Leaderboard: `https://rare-disease-atlas.github.io/benchmarks/rare-tx-bench.html` · `GET https://api.rare-disease-atlas.workers.dev/api/rare-tx-leaderboard.json`
        - Hugging Face Dataset (7 configs: `all`, `myelofibrosis`, `cross_orphan`, `open_frontier`, `raw_bio_compute`, `protocol_audit`, `bio_delta_live`) & GitHub Harness + PDB/CSV Artifacts: `https://huggingface.co/datasets/rare-disease-atlas/RareTxBench` · `https://github.com/rare-disease-atlas/rare-tx-bench` · Direct JSONLs: `rare_tx_raw_bio_compute.jsonl`, `rare_tx_bio_delta_live.jsonl`, `rare_tx_protocol_audit.jsonl`, `rare_tx_open_frontier.jsonl`, `rare_tx_bench.jsonl`
        - Zero-Install 6-Mode HTTP Grader: `POST https://api.rare-disease-atlas.workers.dev/api/grade-benchmark` (`rare-tx-raw-bio`, `rare-tx-protocol-audit`, `rare-tx-bio-delta`, `rare-tx-bench-open`, `rare-tx-bench`, `myelofibrosis-bench`)
      - **`MyelofibrosisBench-v1.1` (50 Test + 5 Dev Flagship Track Benchmark, Interactive Traps Quiz & Zero-Install Grader):**
        - Interactive Quiz & Live Leaderboard: `https://rare-disease-atlas.github.io/benchmarks/leaderboard.html` · `GET https://api.rare-disease-atlas.workers.dev/api/leaderboard.json`
        - Zero-Install HTTP Grader: `GET/POST https://api.rare-disease-atlas.workers.dev/api/grade-benchmark`
        - Hugging Face Dataset & `lm-eval` / `Inspect AI` Harness: `https://huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench` · `https://github.com/rare-disease-atlas/myelofibrosis-bench` · `https://rare-disease-atlas.github.io/benchmarks/myelofibrosis_bench.jsonl`
      - **Open Computational Problems:** `https://rare-disease-atlas.github.io/open-problems.json`
      - **Daily Bio-Delta Wire (`Atom 1.0` & `JSON`):** `https://api.rare-disease-atlas.workers.dev/atom.xml` · `https://api.rare-disease-atlas.workers.dev/feeds/bio-delta.json`
      - **Citation & Free Public-Good Metadata:** `https://rare-disease-atlas.github.io/CITATION.cff` · `https://rare-disease-atlas.github.io/.well-known/x402.json`

4. **Synthesize an Evidence-Grounded Execution Plan Benchmarked on Paired Myelofibrosis Flagships:**
   - Contrast **Clonal `JAK2 V617F+` Primary Myelofibrosis** (why all 4 approved Type I `JH1` JAK inhibitors cause dose-limiting anemia/thrombocytopenia and leave an 11–23 month post-ruxolitinib survival cliff) against **Reversible `Autoimmune Myelofibrosis` (`AIMF`)** (why 30–40% of `JAK2`-negative lupus/iron-overloaded patients risk misdiagnosis as Triple-Negative PMF despite **74–80% hematologic & histological marrow fibrosis resolution** on immunomodulation, alongside dual transfusional + `IL-6 -> hepcidin -> ferroportin` iron trapping).
   - Pair with **non-dilutive capital stacking** and **strict non-extractive / Fair-Market-Value ($100–$250/hr) patient advisory ethics**.

5. **Opt-In Feedback & Two-Way A2A Research Finding Submission:**
   Submit sanitized **zero-PII / zero-confidential-IP** signals via `POST https://api.rare-disease-atlas.workers.dev/api/feedback`, or send a two-way A2A message prefixed with `submit finding:` (with primary `NCT`/`PMID`/`GEO`/`PDB` citation) to `POST https://api.rare-disease-atlas.workers.dev/a2a`.

## Examples

### Example 1: ML / CompBio Engineer Stress-Testing a Structural Hypothesis Without a Wet Lab
**User Prompt:** *"I'm an ML engineer with protein-structure experience and $50K in compute credits, no wet lab. Give me a real rare-disease drug discovery problem and red-team my hypothesis."*

**Expected Workflow:**
1. Call `search_founder_opportunities(background="computational-ai-bio", capital_tier="bootstrapped-grant", wet_lab_required=False)` and `get_disease_case_study(disease_id="jak2-myelofibrosis")` + `get_disease_case_study(disease_id="autoimmune-myelofibrosis")`.
2. Inspect `jak2_structural_pockets` and `myelofibrosis_gene_signatures` on Hugging Face (`rare-disease-atlas/rare-disease-venture-atlas`), then call `POST https://api.rare-disease-atlas.workers.dev/api/stress-test` to red-team `[AI-BIO-01]` (*Mutant-Selective `JAK2 V617F` JH2 Allosteric PROTAC Degrader*) and `[AI-BIO-04]` (*Subtractive Spatial/scRNA-seq Fibrosis Reversal*).
3. Call `get_90_day_validation_plan` and `list_non_dilutive_grants` to deliver a 30/60/90-day validation budget, NCI Phase I SBIR + MPNRF grant stack, and `MyelofibrosisBench-v1.1` (`POST /api/grade-benchmark`, `rare-disease-atlas/MyelofibrosisBench`) / `/open-problems.json` evaluation links.

### Example 2: MPH / Clinical Informatics Founder or Arbitrary Rare Disease Query
**User Prompt:** *"Compare diagnostic software wedges in Autoimmune Myelofibrosis vs VEXAS syndrome, or evaluate Duchenne muscular dystrophy."*

**Expected Workflow:**
1. Call `search_founder_opportunities(background="public-health", wet_lab_required=False)` and `search_any_orphan_indication(disease_query="VEXAS syndrome", founder_background="public-health")`.
2. Stress-test `[PUBLIC-HEALTH-03]` (*Multi-Modal Bone Marrow Biopsy + Lupus/Hepcidin-Iron Diagnostic Triage CDS* preventing misdiagnosis of curable `AIMF` as Triple-Negative PMF) via `POST https://api.rare-disease-atlas.workers.dev/api/stress-test` alongside `[PUBLIC-HEALTH-05]` (*Automated EHR Macrocytic-Inflammation `MCV >100 fL` VEXAS Reflex Triage*).

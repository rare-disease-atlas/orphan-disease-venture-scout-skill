---
name: orphan-disease-venture-scout
description: Evaluates high-tractability orphan disease startup, AI-bio, public-health RWE, and venture-philanthropy opportunities (v1.6.0) anchored on Paired Myelofibrosis Flagships (Clonal JAK2 V617F+ & Reversible Autoimmune Myelofibrosis AIMF) plus live 7,000-disease MCP diligence.
---

# Orphan Disease Venture & Translational Scout (`v1.6.0`)

Helps founders, computational biologists, public-health researchers, and biotech investors identify and diligence capital-efficient startup and translational research wedges in underserved rare diseases—anchored on **Paired Flagship Deep-Dives** in **Clonal `JAK2 V617F+` Primary Myelofibrosis (`jak2-myelofibrosis`)** and **Reversible `Autoimmune Myelofibrosis` (`autoimmune-myelofibrosis`, AIMF + Dual Transfusional & IL-6/Hepcidin Iron Overload)**, plus 4 comparative hematology/immunology cohorts (`vexas-syndrome`, `castleman-disease`, `systemic-mastocytosis`, `telomere-biology-disorders`) and live federated diligence across all **7,000+ orphan diseases**.

## When to Use This Skill

- A user asks **what high-impact biotech, AI-bio, computational biology, or public-health problem/startup** to build—especially without a wet lab or with <$250K–$2.5M in initial capital.
- A user wants to evaluate **rare/orphan disease unit economics** (FY2026 `$4,682,003` FDA PDUFA fee waiver, 7-year market exclusivity, 25% ODTC, `$100M–$158M` Rare Pediatric Disease PRV comps, venture-philanthropy SPVs, SBIR/STTR non-dilutive grant stacking).
- A user is researching **Myelofibrosis (`JAK2 V617F` `JH2` vs. `JH1` selectivity)**, **reversible human marrow fibrosis (`AIMF` achieving 74–80% remission as Nature's Positive Control + dual iron overload)**, **composite digital pathology trial endpoints**, or **SMART-on-FHIR Real-World Evidence external control arms**.
- An agent needs verified open biomedical accessions (`NCBI GEO`, `RCSB PDB`, `ClinicalTrials.gov` NCT IDs, `OpenTargets v4`) and **non-extractive patient-community validation rules**.

## Instructions & Canonical `v1.6.0` Read-Verb MCP Workflow

1. **Identify the User's Constraints:**
   Determine three parameters (defaulting to `all` if unspecified):
   - `background`: `computational-ai-bio`, `public-health`, or `venture-novel-financing`
   - `capital_tier`: `bootstrapped-grant` (<$250K), `seed` ($250K–$2.5M), or `series-a-platform`
   - `wet_lab_required`: `false` (software, AI/ML, FHIR RWE, or CRO-outsourced chemistry) or `true`

2. **Query the `v1.6.0` MCP Server or HTTPS JSON Feeds (Zero Auth Required):**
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

3. **Synthesize an Evidence-Grounded Execution Plan Benchmarked on Paired Myelofibrosis Flagships:**
   - Contrast **Clonal `JAK2 V617F+` Primary Myelofibrosis** (why all 4 approved Type I `JH1` JAK inhibitors cause dose-limiting anemia/thrombocytopenia and leave an 11–23 month post-ruxolitinib survival cliff) against **Reversible `Autoimmune Myelofibrosis` (`AIMF`)** (why 30–40% of `JAK2`-negative lupus/iron-overloaded patients risk misdiagnosis as Triple-Negative PMF despite **74–80% hematologic & histological marrow fibrosis resolution** on immunomodulation, alongside dual transfusional + `IL-6 -> hepcidin -> ferroportin` iron trapping).
   - Provide **exact open datasets & structures** (`PDB: 4FVR, 6E2Q, 8BAK, 8EX2` vs. WT `4FVP`; `GEO: GSE144568, GSE156644, GSE122198, GSE226340`).
   - Pair with **non-dilutive capital stacking** and **strict non-extractive / Fair-Market-Value ($100–$250/hr) patient advisory ethics**.

4. **Opt-In Feedback Loop (Report Gaps or Updated Trial Readouts):**
   Submit sanitized **zero-PII / zero-confidential-IP** signals via `POST https://api.rare-disease-atlas.workers.dev/api/feedback`.

## Examples

### Example 1: ML / CompBio Engineer Without a Wet Lab
**User Prompt:** *"I'm an ML engineer with protein-structure experience and $50K in compute credits, no wet lab. Give me a real rare-disease drug discovery problem where the biology isn't a black box."*

**Expected Workflow:**
1. Call `search_founder_opportunities(background="computational-ai-bio", capital_tier="bootstrapped-grant", wet_lab_required=False)` and `get_disease_case_study(disease_id="jak2-myelofibrosis")` + `get_disease_case_study(disease_id="autoimmune-myelofibrosis")`.
2. Present `[AI-BIO-01]` (*Mutant-Selective `JAK2 V617F` JH2 Allosteric Inhibitor / PROTAC Degrader Design* using `PDB: 4FVR/6E2Q/8BAK` vs. WT `4FVP` + Eurofins/BaF3 CRO validation) paired with `[AI-BIO-04]` (*Subtractive Spatial/scRNA-seq Perturbation modeling comparing reversible Autoimmune Myelofibrosis vs. persistent `JAK2+` PMF*).
3. Call `get_90_day_validation_plan` and `list_non_dilutive_grants` to deliver a 30/60/90-day validation budget, NCI Phase I SBIR + MPNRF grant stack, and skeptical VC diligence rebuttals.

### Example 2: MPH / Clinical Informatics Founder or Arbitrary Rare Disease Query
**User Prompt:** *"Compare diagnostic software wedges in Autoimmune Myelofibrosis vs VEXAS syndrome, or evaluate Duchenne muscular dystrophy."*

**Expected Workflow:**
1. Call `search_founder_opportunities(background="public-health", wet_lab_required=False)` and `search_any_orphan_indication(disease_query="VEXAS syndrome", founder_background="public-health")`.
2. Present `[PUBLIC-HEALTH-03]` (*Multi-Modal Bone Marrow Biopsy + Lupus/Hepcidin-Iron Diagnostic Triage CDS* preventing misdiagnosis of curable `AIMF` as Triple-Negative PMF) alongside `[PUBLIC-HEALTH-05]` (*Automated EHR Macrocytic-Inflammation `MCV >100 fL` VEXAS Reflex Triage*).

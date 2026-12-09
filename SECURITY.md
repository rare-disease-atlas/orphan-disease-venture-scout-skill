# Security Policy

## Security & Privacy Posture

The **Orphan Disease Venture & Translational Scout (`SKILL.md`)** repository is a read-only agent instruction set and zero-dependency Python helper designed with a strict defense-in-depth posture:

- **Zero Third-Party Runtime Dependencies:** The optional CLI helper (`scripts/query_atlas.py`) uses only the Python `>= 3.10` standard library, eliminating transitive PyPI supply-chain risk.
- **Read-Only Scientific Corpus (`readOnlyHint: true`):** All canonical companion MCP tools (`search_founder_opportunities`, `get_disease_case_study`, `list_non_dilutive_grants`, `get_validation_communities`, `get_90_day_validation_plan`, `search_any_orphan_indication`) are strictly read-only with `destructiveHint: false` and require zero API keys or user credentials.
- **Zero-PII / Zero-PHI Policy:** Never include patient-identifiable data (PHI), personal identifiers (PII), or private API credentials in agent prompts, skill payloads, or issue submissions.
- **Transport Security:** All companion endpoints (`https://api.rare-disease-atlas.workers.dev/mcp`, `https://rare-disease-atlas.github.io`) enforce HTTPS/TLS 1.3 and `Strict-Transport-Security`.

## Reporting a Vulnerability

Please **do not** disclose exploitable security vulnerabilities in public GitHub issues.

Report vulnerabilities privately via **GitHub Private Vulnerability Reporting**:
- <https://github.com/rare-disease-atlas/orphan-disease-venture-scout-skill/security/advisories/new>

Please exclude all personal health information (PHI) and personal identifiers (PII) from reports. Validated security reports are triaged within 72 hours.

#!/usr/bin/env python3
"""Zero-dependency CLI helper for the orphan-disease-venture-scout skill (v1.6.0)."""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request

EDGE_URL = "https://api.rare-disease-atlas.workers.dev/api/match"
STRESS_TEST_URL = "https://api.rare-disease-atlas.workers.dev/api/stress-test"
FALLBACK_URLS = (
    "https://atlas.rare-disease-atlas.workers.dev/opportunities.json",
    "https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas/resolve/main/opportunities.json",
    "https://rare-disease-atlas.github.io/opportunities.json",
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Query Rare Disease Venture Atlas (v1.6.0) opportunities or stress-test an orphan hypothesis."
    )
    parser.add_argument(
        "--background",
        default="all",
        help="computational-ai-bio | public-health | venture-novel-financing | all",
    )
    parser.add_argument(
        "--disease",
        default="all",
        help="jak2-myelofibrosis | autoimmune-myelofibrosis | vexas-syndrome | castleman-disease | systemic-mastocytosis | telomere-biology-disorders | all",
    )
    parser.add_argument(
        "--no-wet-lab",
        action="store_true",
        help="Filter to zero-wet-lab blueprints only",
    )
    parser.add_argument(
        "--stress-test",
        default="",
        help="Optional candidate drug/diagnostic/venture hypothesis to red-team via POST /api/stress-test",
    )
    args = parser.parse_args()

    if args.stress_test:
        payload = json.dumps(
            {
                "hypothesis": args.stress_test,
                "disease_id": args.disease if args.disease != "all" else "jak2-myelofibrosis",
                "background": args.background,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            STRESS_TEST_URL,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "orphan-disease-venture-scout-skill/1.6.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            print(json.dumps(json.loads(resp.read().decode("utf-8")), indent=2))
        return 0

    params: dict[str, str] = {"background": args.background, "disease_id": args.disease}
    if args.no_wet_lab:
        params["wet_lab"] = "false"

    url = f"{EDGE_URL}?{urllib.parse.urlencode(params)}"
    try:
        req = urllib.request.Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": "orphan-disease-venture-scout-skill/1.6.0",
            },
        )
        with urllib.request.urlopen(req, timeout=6) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception:
        data = None
        for fb in FALLBACK_URLS:
            try:
                with urllib.request.urlopen(fb, timeout=6) as resp:
                    raw = json.loads(resp.read().decode("utf-8"))
                    data = {
                        "matched_count": len(raw.get("opportunities", [])),
                        "opportunities": raw.get("opportunities", []),
                    }
                    break
            except Exception:
                continue
        if data is None:
            raise RuntimeError("All Atlas endpoints unreachable")

    print(json.dumps(data, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Zero-dependency CLI helper for the orphan-disease-venture-scout skill (v1.6.0)."""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request

EDGE_URL = "https://api.rare-disease-atlas.workers.dev/api/match"
FALLBACK_URLS = (
    "https://atlas.rare-disease-atlas.workers.dev/opportunities.json",
    "https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas/resolve/main/opportunities.json",
    "https://rare-disease-atlas.github.io/opportunities.json",
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Query Rare Disease Venture Atlas (v1.6.0) opportunities anchored on Paired Myelofibrosis Flagships."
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
    args = parser.parse_args()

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

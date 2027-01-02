"""CLI for UBI Auto Telematics Pricing Lab + LM Studio."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional, Sequence

from .engine import demo_driver_fleet, price_ubi_driver, query_lm_studio_ubi_brief
from .report import generate_html_report


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="UBI Auto Telematics Pricing + Local LM Studio Brief")
    parser.add_argument("--lm-studio", action="store_true", help="Query local LM Studio for pricing memo")
    parser.add_argument("--lm-studio-url", default="http://localhost:1234/v1")
    parser.add_argument("--model", default="local-model")
    parser.add_argument("--report", type=Path, default=None)
    args = parser.parse_args(argv)

    results = [price_ubi_driver(d) for d in demo_driver_fleet()]
    if args.lm_studio:
        brief, mode = query_lm_studio_ubi_brief(results, base_url=args.lm_studio_url, model=args.model)
    else:
        brief, mode = query_lm_studio_ubi_brief(results, base_url="http://127.0.0.1:1/offline", timeout=0.05)

    print(f"=== UBI Auto Telematics Pricing ({len(results)} drivers) ===")
    for r in results:
        print(f"  {r.driver_id} | Score={r.safety_score:5.1f} | Z={r.credibility_z:.2f} | Rel={r.blended_relativity:.3f}x | Prem=${r.final_annual_premium:7,.2f} | {r.tier}")
    print(f"  Brief [{mode}]: {brief}")
    if args.report is not None:
        generate_html_report(results, brief, mode, output_path=args.report)
        print(f"Saved HTML report to {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

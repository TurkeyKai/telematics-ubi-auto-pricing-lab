"""Warm editorial HTML + SVG report for UBI Auto Telematics Pricing."""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from .engine import UBIPricingResult


def _score_svg(results: Sequence[UBIPricingResult]) -> str:
    w, h = 720, 44 + len(results) * 44
    bars = []
    for idx, r in enumerate(results):
        y = 20 + idx * 44
        bw = (r.safety_score / 100.0) * 400
        col = "#15803d" if r.safety_score >= 85 else ("#ea580c" if r.safety_score >= 68 else "#991b1b")
        bars.append(
            f'<text x="16" y="{y + 18}" font-size="13" fill="#3d2b1f" font-weight="700">{r.driver_id} (Z={r.credibility_z:.2f})</text>'
            f'<rect x="175" y="{y + 4}" width="{bw:.1f}" height="22" rx="6" fill="{col}"/>'
            f'<text x="{183 + bw:.1f}" y="{y + 19}" font-size="12" fill="#7c2d12" font-weight="600">{r.safety_score:.1f}/100 ({r.blended_relativity:.2f}x)</text>'
        )
    return f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="{w}" height="{h}" rx="12" fill="#fffcf8" stroke="#efd8c2"/>{"".join(bars)}</svg>'


def generate_html_report(
    results: Sequence[UBIPricingResult],
    brief: str,
    mode: str,
    output_path: Optional[Path] = None,
) -> str:
    rows = "".join(
        f"<tr><td><strong>{r.driver_id}</strong></td><td>{r.safety_score:.1f}</td><td>{r.credibility_z:.2f}</td>"
        f"<td>{r.blended_relativity:.3f}x</td><td><strong>${r.final_annual_premium:,.2f}</strong></td><td>{r.discount_pct:+.1f}%</td><td>{r.tier}</td></tr>"
        for r in results
    )
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>UBI Telematics Auto Pricing Report</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:linear-gradient(135deg,#fdfaf5,#fff4e6,#fae8d0);color:#3d2b1f;margin:0;padding:32px;}}
.wrap{{max-width:960px;margin:0 auto;background:#fffcf8;border:1px solid #efd8c2;border-radius:18px;padding:32px;}}
h1{{color:#7c2d12;margin-top:0;}} h2{{color:#9a3412;border-bottom:1px solid #efd8c2;padding-bottom:6px;}}
.memo{{background:#fef3c7;border-left:4px solid #c2410c;padding:14px 18px;border-radius:8px;margin:16px 0;}}
table{{width:100%;border-collapse:collapse;margin-top:12px;}} th,td{{padding:9px 12px;border-bottom:1px solid #f3e2cf;text-align:left;}} th{{background:#fff4e6;color:#7c2d12;}}
</style></head><body><div class="wrap">
<h1>UBI Auto Telematics &amp; Buhlmann Credibility Pricing Report</h1>
<div class="memo"><strong>Actuarial Pricing Brief ({mode}):</strong><br>{brief}</div>
<h2>Driver Safety Scores &amp; Credibility Weights</h2>
{_score_svg(results)}
<h2>Policy Renewal Schedule</h2>
<table><thead><tr><th>Driver</th><th>Safety</th><th>Cred Z</th><th>Relativity</th><th>Renewal Prem</th><th>Discount</th><th>Tier</th></tr></thead>
<tbody>{rows}</tbody></table>
</div></body></html>"""
    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(html, encoding="utf-8")
    return html

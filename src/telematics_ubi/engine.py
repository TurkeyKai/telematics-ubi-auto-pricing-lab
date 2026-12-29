"""Zero-dependency UBI Auto Telematics Risk Scorer, Buhlmann Credibility & LM Studio Coach."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import List, Sequence, Tuple


@dataclass(frozen=True)
class DriverTelematics:
    driver_id: str
    base_annual_premium: float
    miles_driven: float
    hard_brakes_per_100mi: float
    rapid_accel_per_100mi: float
    night_driving_pct: float  # 0.0 to 1.0
    speeding_pct: float  # 0.0 to 1.0


@dataclass(frozen=True)
class UBIPricingResult:
    driver_id: str
    safety_score: float  # 0-100
    credibility_z: float  # Buhlmann Z = miles / (miles + K)
    raw_telematics_factor: float
    blended_relativity: float
    final_annual_premium: float
    discount_pct: float
    tier: str


def price_ubi_driver(driver: DriverTelematics, credibility_k: float = 2000.0) -> UBIPricingResult:
    """Score telematics behavior, apply Buhlmann credibility Z, and compute UBI renewal premium."""
    if driver.base_annual_premium <= 0.0:
        raise ValueError("base_annual_premium must be positive")
    if driver.miles_driven < 0.0:
        raise ValueError("miles_driven must be non-negative")
    if not (0.0 <= driver.night_driving_pct <= 1.0 and 0.0 <= driver.speeding_pct <= 1.0):
        raise ValueError("night_driving_pct and speeding_pct must be in [0, 1]")

    penalty = (
        driver.hard_brakes_per_100mi * 7.5
        + driver.rapid_accel_per_100mi * 5.0
        + driver.night_driving_pct * 35.0
        + driver.speeding_pct * 60.0
    )
    score = max(10.0, min(100.0, 100.0 - penalty))
    # Map safety score [10, 100] -> raw relativity [1.45, 0.72]
    raw_factor = 1.45 - ((score - 10.0) / 90.0) * 0.73
    z = driver.miles_driven / (driver.miles_driven + credibility_k)
    blended = z * raw_factor + (1.0 - z) * 1.0
    final_prem = driver.base_annual_premium * blended
    discount = (1.0 - blended) * 100.0

    if score >= 85.0:
        tier = "GOLD_SAFE_DRIVER"
    elif score >= 68.0:
        tier = "STANDARD_DRIVER"
    else:
        tier = "HIGH_RISK_SURCHARGE"

    return UBIPricingResult(
        driver_id=driver.driver_id,
        safety_score=score,
        credibility_z=z,
        raw_telematics_factor=raw_factor,
        blended_relativity=blended,
        final_annual_premium=final_prem,
        discount_pct=discount,
        tier=tier,
    )


def query_lm_studio_ubi_brief(
    results: Sequence[UBIPricingResult],
    base_url: str = "http://localhost:1234/v1",
    model: str = "local-model",
    timeout: float = 8.0,
) -> Tuple[str, str]:
    """Query local LM Studio for an InsurTech UBI fleet pricing & coaching summary."""
    avg_score = sum(r.safety_score for r in results) / max(1, len(results))
    gold_n = sum(1 for r in results if r.tier == "GOLD_SAFE_DRIVER")
    risk_n = sum(1 for r in results if r.tier == "HIGH_RISK_SURCHARGE")
    fallback = (
        f"Offline Deterministic UBI Pricing Summary: Evaluated {len(results)} connected auto policies "
        f"with average safety score {avg_score:.1f}/100 ({gold_n} Gold Safe Drivers earning discounts, "
        f"{risk_n} High-Risk drivers flagged for Buhlmann credibility-weighted surcharges)."
    )
    items = [f"{r.driver_id}:score={r.safety_score:.0f},Z={r.credibility_z:.2f},rel={r.blended_relativity:.2f}x" for r in results]
    prompt = f"You are an Auto P&C Pricing Actuary. Summarize this UBI telematics cohort in 3 crisp sentences: {', '.join(items)}."
    payload = json.dumps(
        {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.2, "max_tokens": 180}
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["choices"][0]["message"]["content"].strip()
            if text:
                return text, "lm_studio_live"
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, ValueError, OSError):
        pass
    return fallback, "offline_fallback"


def demo_driver_fleet() -> List[DriverTelematics]:
    return [
        DriverTelematics("DRV-01", 2100.0, miles_driven=8500.0, hard_brakes_per_100mi=0.4, rapid_accel_per_100mi=0.5, night_driving_pct=0.04, speeding_pct=0.02),
        DriverTelematics("DRV-02", 2100.0, miles_driven=600.0, hard_brakes_per_100mi=0.5, rapid_accel_per_100mi=0.6, night_driving_pct=0.06, speeding_pct=0.03),
        DriverTelematics("DRV-03", 2100.0, miles_driven=9200.0, hard_brakes_per_100mi=1.8, rapid_accel_per_100mi=1.5, night_driving_pct=0.14, speeding_pct=0.08),
        DriverTelematics("DRV-04", 2100.0, miles_driven=7400.0, hard_brakes_per_100mi=3.6, rapid_accel_per_100mi=2.9, night_driving_pct=0.30, speeding_pct=0.22),
    ]

"""Unit tests for telematics_ubi."""

from __future__ import annotations

import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from telematics_ubi import DriverTelematics, demo_driver_fleet, generate_html_report, price_ubi_driver, query_lm_studio_ubi_brief


class _MockHTTPResponse:
    def __init__(self, payload: dict) -> None:
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> "_MockHTTPResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None


class TestTelematicsUBI(unittest.TestCase):
    def test_safe_high_mileage_driver_earns_discount(self) -> None:
        res = price_ubi_driver(demo_driver_fleet()[0])
        self.assertEqual(res.tier, "GOLD_SAFE_DRIVER")
        self.assertLess(res.blended_relativity, 1.0)
        self.assertGreater(res.discount_pct, 10.0)

    def test_low_mileage_credibility_shrinks_toward_unity(self) -> None:
        high_mi = price_ubi_driver(demo_driver_fleet()[0])
        low_mi = price_ubi_driver(demo_driver_fleet()[1])
        self.assertGreater(high_mi.credibility_z, low_mi.credibility_z)
        self.assertLess(abs(low_mi.blended_relativity - 1.0), abs(high_mi.blended_relativity - 1.0))

    def test_high_risk_driver_receives_surcharge(self) -> None:
        risky = price_ubi_driver(demo_driver_fleet()[3])
        self.assertEqual(risky.tier, "HIGH_RISK_SURCHARGE")
        self.assertGreater(risky.blended_relativity, 1.0)
        self.assertGreater(risky.final_annual_premium, 2100.0)

    def test_lm_studio_live_mock_and_offline_fallback(self) -> None:
        results = [price_ubi_driver(d) for d in demo_driver_fleet()]
        mock_resp = _MockHTTPResponse({"choices": [{"message": {"content": "Recommend 20% Gold discount and telematics coaching for DRV-04."}}]})
        with patch("urllib.request.urlopen", return_value=mock_resp):
            txt, mode = query_lm_studio_ubi_brief(results)
        self.assertEqual(mode, "lm_studio_live")
        self.assertIn("Gold discount", txt)

        with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("offline")):
            fb, mode_fb = query_lm_studio_ubi_brief(results)
        self.assertEqual(mode_fb, "offline_fallback")
        self.assertIn("Offline Deterministic", fb)

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            price_ubi_driver(DriverTelematics("X", -100.0, 1000.0, 0.5, 0.5, 0.1, 0.1))
        with self.assertRaises(ValueError):
            price_ubi_driver(DriverTelematics("X", 2000.0, 1000.0, 0.5, 0.5, 1.5, 0.1))

    def test_warm_svg_html_report_generation(self) -> None:
        results = [price_ubi_driver(d) for d in demo_driver_fleet()]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ubi.html"
            doc = generate_html_report(results, "Test brief", "offline_fallback", output_path=out)
            self.assertTrue(out.exists())
            self.assertIn("<svg", doc)
            self.assertIn("UBI Auto Telematics", doc)


if __name__ == "__main__":
    unittest.main()

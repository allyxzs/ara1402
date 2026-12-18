import json
import os
import re
import sys
import unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from meteor_watch.core import (SHOWERS, activity_factor, chart_svg, demo_plan,
                               is_active, moon_factor, plan, radiant_factor,
                               radiant_max_altitude_deg, rating)
from meteor_watch.web import PAGE
from datetime import date

ROOT = os.path.join(os.path.dirname(__file__), "..")
BY_ID = {s["id"]: s for s in SHOWERS}

I18N_KEYS = ["title", "subtitle", "streakfield", "skyhint", "tonight", "visible",
             "bestzhr", "daysto", "activecount", "catalog", "planhead", "tryhead",
             "tryhint", "datelabel", "latlabel", "moonlabel", "planbtn", "limits",
             "perhour", "peak", "radiant", "window", "excellent", "good", "fair",
             "low", "inactive", "after_midnight", "pre_dawn", "evening_onwards",
             "north", "south", "overhead", "dark_site", "recline", "look_away",
             "adapt_eyes", "shield_moon", "wait_for_peak", "ok", "err"]


class TestMeteor(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(len(SHOWERS), 8)
        self.assertEqual({s["id"] for s in SHOWERS},
                         {"quadrantids", "lyrids", "eta_aquariids", "perseids",
                          "orionids", "leonids", "geminids", "ursids"})
        for s in SHOWERS:
            self.assertGreater(s["zhr"], 0)
            for lang in ("en", "pt", "es"):
                self.assertTrue(s["name"][lang])
                self.assertTrue(s["radiant"][lang])

    def test_demo(self):
        d = demo_plan()
        self.assertEqual(d["date"], "2026-12-13")
        self.assertEqual(d["best_tonight"]["id"], "geminids")
        self.assertEqual(d["best_tonight"]["estimated_visible_per_hour"], 37.8)
        self.assertEqual(d["next_peak"]["id"], "geminids")
        self.assertEqual(d["next_peak"]["days_to_peak"], 1)
        self.assertEqual(d["active_count"], 1)

    def test_active_window_wraps_year(self):
        q = BY_ID["quadrantids"]
        self.assertTrue(is_active(q, date(2026, 12, 30)))
        self.assertTrue(is_active(q, date(2027, 1, 3)))
        self.assertFalse(is_active(q, date(2026, 6, 1)))
        self.assertEqual(activity_factor(q, date(2026, 6, 1)), 0.0)
        self.assertEqual(activity_factor(BY_ID["perseids"], date(2026, 8, 13)), 1.0)

    def test_latitude_and_moon_effects(self):
        perseids = BY_ID["perseids"]
        # Far-north radiant barely rises from deep southern latitudes.
        self.assertGreater(radiant_factor(perseids, 45), radiant_factor(perseids, -35))
        self.assertEqual(radiant_factor(BY_ID["ursids"], -23.5), 0.0)
        self.assertEqual(radiant_max_altitude_deg(BY_ID["geminids"], 33), 90.0)
        self.assertEqual(moon_factor(0.0), 1.0)
        self.assertEqual(moon_factor(1.0), 0.25)
        dark = plan({"date": "2026-08-13", "latitude": 45, "moon_illumination": 0})
        full = plan({"date": "2026-08-13", "latitude": 45, "moon_illumination": 1})
        self.assertGreater(dark["best_tonight"]["estimated_visible_per_hour"],
                           full["best_tonight"]["estimated_visible_per_hour"])
        self.assertIn("shield_moon", full["advice"])

    def test_plan_ranking_and_next_peak(self):
        d = plan({"date": "2026-05-05", "latitude": -23.5, "moon_illumination": 0.1})
        self.assertEqual(d["best_tonight"]["id"], "eta_aquariids")
        self.assertEqual(d["next_peak"]["id"], "eta_aquariids")
        self.assertEqual(d["next_peak"]["days_to_peak"], 1)
        rates = [r["estimated_visible_per_hour"] for r in d["showers"]]
        self.assertEqual(rates, sorted(rates, reverse=True))

    def test_rating_bands(self):
        self.assertEqual(rating(50), "excellent")
        self.assertEqual(rating(20), "good")
        self.assertEqual(rating(7), "fair")
        self.assertEqual(rating(1), "low")
        self.assertEqual(rating(0), "inactive")

    def test_errors(self):
        for bad in ({}, {"date": "13/12/2026", "latitude": 0},
                    {"date": "2026-12-13"},
                    {"date": "2026-12-13", "latitude": 999},
                    {"date": "2026-12-13", "latitude": 0, "moon_illumination": 2}):
            with self.assertRaises(ValueError):
                plan(bad)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Geminids", chart_svg())
        self.assertIn("#fbbf24", chart_svg())

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1402-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "#fbbf24"]:
            self.assertIn(needle, PAGE)
        # Same key set in the three dictionaries: every key appears 3 times.
        for key in I18N_KEYS:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z_])' + key + r':"', PAGE)),
                             3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg", "14020"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/observacao.json"), encoding="utf-8") as fh:
            d = plan(json.load(fh))
        self.assertEqual(d["best_tonight"]["id"], "geminids")


if __name__ == "__main__":
    unittest.main()

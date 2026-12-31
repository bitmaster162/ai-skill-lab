#!/usr/bin/env python3
"""Read-only, in-memory route-admission acceptance fixtures for T1.5."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from guide_route_admission import (
    APPROVED_ADDITIONAL_GUIDE_SLUGS,
    BASELINE_ROUTES,
    ORIGIN,
    RouteAdmissionError,
    admitted_route_count,
    admitted_routes,
    require_canonical_urls,
    require_public_html,
    require_route_set,
)

LIVE = Path(__file__).resolve().parents[1] / "deploy" / "live"
SYNTHETIC = "fixture-second-guide"
PAIR = {f"/guides/{SYNTHETIC}", f"/en/guides/{SYNTHETIC}"}


FUTURE_RELEASE = "T1_6F2_ADULT_FIRST_TASKS_R1"
FUTURE_PAIR = frozenset({
    "/guides/ai-first-tasks-for-adults",
    "/en/guides/ai-first-tasks-for-adults",
})


def expected_live_routes() -> frozenset[str]:
    """Preserve 52 historical routes; require two SHA-admitted future routes."""
    release = json.loads((LIVE / "_release.json").read_text(encoding="utf-8")).get("release_id")
    from seo_method_static_release_profile_r1 import inherited_gate_family
    from restored_guides_release import RELEASE_ID as restored_guides_id
    from r711_ahrefs_safety_release import RELEASE_ID as r711_id, NEW_ROUTES as r711_new_routes
    from mobile_lang_focus_a11y_release import RELEASE_ID as mobile_id
    from turnstile_antispam_release import RELEASE_ID as turnstile_id, verify as turnstile_verify
    import turnstile_r2_release as turnstile_r2
    if release == turnstile_r2.RELEASE_ID:
        turnstile_r2.verify()
    if release == turnstile_id:
        turnstile_verify()
    if release in (r711_id, mobile_id, turnstile_id, turnstile_r2.RELEASE_ID):
        slugs = ("ai-start-for-adults", "ai-pilot-for-small-business")
        restored = {f"{prefix}/guides/{slug}" for prefix in ("", "/en") for slug in slugs}
        return BASELINE_ROUTES | FUTURE_PAIR | {"/phuket-universe", "/en/phuket-universe"} | restored | r711_new_routes
    if release in (
        restored_guides_id,
        "AISL_R2_NOJS_P2P3_LOCAL_REVIEW_9b5e13d9441e8716cd9306e4ab10d77c35ddfe303b17bb1aba70997624f26425",
    ):
        slugs = ("ai-start-for-adults", "ai-pilot-for-small-business")
        restored = {f"{prefix}/guides/{slug}" for prefix in ("", "/en") for slug in slugs}
        return BASELINE_ROUTES | FUTURE_PAIR | {"/phuket-universe", "/en/phuket-universe"} | restored
    release = inherited_gate_family(release)
    if release in ('PHUKET_UNIVERSE_U1_STATIC_R3_20261014', 'PHUKET_UNIVERSE_U1_AGENCY_TERMS_R5_20261014', 'PHUKET_UNIVERSE_U2_EMPTY_CATALOG_R6_20261014', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7_20261015', 'PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015'):
        return BASELINE_ROUTES | FUTURE_PAIR | frozenset({"/phuket-universe", "/en/phuket-universe"})
    return BASELINE_ROUTES | FUTURE_PAIR if release == FUTURE_RELEASE else BASELINE_ROUTES


class RouteAdmissionTest(unittest.TestCase):
    def test_no_new_slug_has_release_authority(self) -> None:
        self.assertEqual(APPROVED_ADDITIONAL_GUIDE_SLUGS, frozenset())
        self.assertEqual(admitted_routes(), expected_live_routes())
        self.assertEqual(admitted_route_count(), len(expected_live_routes()))

    def test_52_baseline_exact(self) -> None:
        self.assertEqual(len(BASELINE_ROUTES), 52)
        self.assertEqual(require_route_set(sorted(BASELINE_ROUTES), approved_slugs=[]), 52)

    def test_existing_static_html(self) -> None:
        self.assertEqual(require_public_html(LIVE), len(expected_live_routes()))

    def test_existing_sitemap_exact(self) -> None:
        urls = re.findall(
            r"<loc>(https://[^<]+)</loc>",
            (LIVE / "sitemap.xml").read_text(encoding="utf-8"),
        )
        self.assertEqual(require_canonical_urls(urls), len(expected_live_routes()))

    def test_existing_llms_exact(self) -> None:
        urls = re.findall(
            r"\]\((https://[^)]+)\)",
            (LIVE / "llms.txt").read_text(encoding="utf-8"),
        )
        self.assertEqual(require_canonical_urls(urls), len(expected_live_routes()))

    def test_54_pair_explicitly_admitted(self) -> None:
        candidate = BASELINE_ROUTES | PAIR
        self.assertEqual(require_route_set(candidate, approved_slugs=[SYNTHETIC]), 54)
        self.assertEqual(
            require_canonical_urls(
                [ORIGIN + path for path in candidate],
                approved_slugs=[SYNTHETIC],
            ),
            54,
        )

    def test_53_single_locale_rejected(self) -> None:
        candidate = BASELINE_ROUTES | {f"/guides/{SYNTHETIC}"}
        with self.assertRaisesRegex(RouteAdmissionError, "missing="):
            require_route_set(candidate, approved_slugs=[SYNTHETIC])

    def test_54_unapproved_pair_rejected(self) -> None:
        with self.assertRaisesRegex(RouteAdmissionError, "unexpected="):
            require_route_set(BASELINE_ROUTES | PAIR)

    def test_54_wrong_slug_rejected(self) -> None:
        with self.assertRaises(RouteAdmissionError):
            require_route_set(
                BASELINE_ROUTES | PAIR, approved_slugs=["some-other-guide"]
            )

    def test_replacement_of_a_baseline_route_rejected(self) -> None:
        with self.assertRaises(RouteAdmissionError):
            require_route_set((BASELINE_ROUTES - {"/personal"}) | {"/altered"})

    def test_duplicate_route_rejected(self) -> None:
        with self.assertRaisesRegex(RouteAdmissionError, "duplicate"):
            require_route_set(list(BASELINE_ROUTES) + ["/personal"])

    def test_duplicate_sitemap_url_rejected(self) -> None:
        urls = [ORIGIN + route for route in BASELINE_ROUTES]
        with self.assertRaisesRegex(RouteAdmissionError, "duplicate"):
            require_canonical_urls(urls + [ORIGIN + "/personal"])

    def test_wrong_origin_rejected(self) -> None:
        urls = [ORIGIN + route for route in BASELINE_ROUTES]
        urls[0] = urls[0].replace(ORIGIN, "https://wrong.example")
        with self.assertRaises(RouteAdmissionError):
            require_canonical_urls(urls)

    def test_invalid_slug_rejected(self) -> None:
        for slug in ("../admin", "UPPER", "hello_world", "", "a--b"):
            with self.subTest(slug=slug), self.assertRaises(RouteAdmissionError):
                admitted_routes([slug])

    def test_baseline_slug_cannot_be_reapproved(self) -> None:
        with self.assertRaisesRegex(RouteAdmissionError, "duplicates baseline"):
            admitted_routes(["ai-safety-for-kids"])

    def test_duplicate_approval_rejected(self) -> None:
        with self.assertRaisesRegex(RouteAdmissionError, "duplicate guide"):
            admitted_routes([SYNTHETIC, SYNTHETIC])


if __name__ == "__main__":
    unittest.main(verbosity=2)

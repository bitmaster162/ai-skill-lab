"""Offline R2 admission. R1's original tests run separately at the exact parent."""
import unittest
from unittest.mock import patch
import turnstile_r2_release as r
from adult_analytics_lineage import current_release
from seo_method_static_release_profile_r1 import inherited_gate_family


class ReleaseTests(unittest.TestCase):
    def test_manifest_and_lineage(self):
        self.assertIs(current_release(), r)
        m = r.verify()
        self.assertEqual(m["parent_manifest_sha256"], r.parent.MANIFEST_SHA)
        self.assertEqual(inherited_gate_family(m["release_id"]),
                         "PHUKET_UNIVERSE_U3_E38_DORMANT_R7B_20261015")
        before, after = r.rows(r.parent_manifest()), r.rows(m)
        self.assertEqual(set(before), set(after))
        self.assertEqual([k for k in after if before[k] != after[k]], ["matcher-v2.js"])
        self.assertEqual(after["matcher-v2.js"], (17695,
            "76a2733f3e78a0f4c0589bc4951b73219b60c3883c9ff6b6dec218a2348a81e6"))
        self.assertEqual(len(r.parent.attribute_only_html_paths()), 4)

    def test_old_unknown_or_rewritten_manifest(self):
        raw = (r.LIVE / "_release.json").read_bytes()
        old = r.git("show", f"{r.PARENT_COMMIT}:deploy/live/_release.json")
        for bad in (old, b"{}", raw+b" ", raw.replace(r.PARENT_SHA.encode(), b"0"*64),
                    raw.replace(r.PAYLOAD_SHA.encode(), b"0"*64), raw.replace(b"RC1", b"RC2")):
            with self.assertRaisesRegex(ValueError, "R2 manifest"):
                r.verify(manifest_override=bad)

    def test_asset_tamper_and_extra(self):
        for name in ["matcher-v2.js", "vercel.json", "lead-form-runtime.js",
                     "start.html", "en/start.html", "matcher.html", "en/matcher.html", "other.js"]:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "static bytes|unknown override"):
                r.verify(static_overrides={name: b"changed"})

    def test_source_pins(self):
        for rel in r.SOURCE_SHA:
            with self.subTest(name=rel), patch.dict(r.SOURCE_SHA, {rel: "0"*64}):
                with self.assertRaisesRegex(ValueError, "source bytes"):
                    r.verify()


if __name__ == "__main__":
    unittest.main()

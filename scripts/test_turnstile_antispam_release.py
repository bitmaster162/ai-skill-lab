"""Independent source-only successor admission and negative controls."""
import json
import re
import unittest
from pathlib import Path
import turnstile_antispam_release as release
import turnstile_r2_release as successor

if __name__ == "__main__" and successor.active():
    successor.replay_parent_test("test_turnstile_antispam_release.py")
    raise SystemExit(0)


class TestTurnstileSuccessor(unittest.TestCase):
    def test_exact_candidate_and_parent(self):
        m = release.verify()
        self.assertEqual(release.sha(release.original("deploy/live/_release.json")),
                         release.PARENT_SHA)
        self.assertEqual(m["file_count"], 118)
        self.assertEqual(m["payload_sha256"], release.PAYLOAD_SHA)
        self.assertEqual(set(m), {"schema", "release_id", "patch_id", "parent_manifest_sha256",
                                  "file_count", "payload_sha256", "files"})
        self.assertEqual(release.sha((release.ROOT/"scripts/mobile_lang_focus_a11y_release.py").read_bytes()),
                         release.sha(release.original("scripts/mobile_lang_focus_a11y_release.py")))

    def test_tampered_manifest_and_static_bytes_denied(self):
        raw = (release.LIVE/"_release.json").read_bytes()
        for fake in (raw+b" ", release.original("deploy/live/_release.json"),
                     raw.replace(b"AISL_TURNSTILE",b"AISL_WRONG___",1)):
            with self.subTest(fake=fake[:32]):
                with self.assertRaises(ValueError):
                    release.verify(manifest_override=fake)
        for rel in release.CHANGED:
            with self.subTest(rel=rel):
                with self.assertRaises(ValueError):
                    release.verify(static_overrides={rel:b"tampered"})
        with self.assertRaises(ValueError):
            release.verify(static_overrides={"new.html":b"extra"})

    def test_attribute_only_freshness_boundary(self):
        expected = frozenset("deploy/live/"+rel for rel in
                             ("en/matcher.html", "en/start.html", "matcher.html", "start.html"))
        self.assertEqual(release.attribute_only_html_paths(), expected)
        for rel in ("en/matcher.html", "en/start.html", "matcher.html", "start.html"):
            raw = (release.LIVE/rel).read_bytes()
            with self.subTest(rel=rel):
                with self.assertRaises(ValueError):
                    release.attribute_only_html_paths(overrides={rel:raw+b"changed content"})
        with self.assertRaises(ValueError):
            release.attribute_only_html_paths(overrides={"about.html":b"changed content"})
        raw = (release.LIVE/"start.html").read_bytes()
        with self.assertRaises(ValueError):
            release.attribute_only_html_paths(overrides={"start.html":raw+b' data-lead-turnstile-sitekey="other"'})

    def test_exact_disjoint_default_and_policy_tamper_denied(self):
        new = (release.LIVE/"vercel.json").read_bytes()
        old = release.original("deploy/live/vercel.json")
        self.assertTrue(release.validate_csp(new, old))
        for p in release.LIVE.rglob("*.html"):
            rel = p.relative_to(release.LIVE).as_posix()
            path = "/" if rel == "index.html" else "/"+rel.removesuffix(".html")
            self.assertEqual(bool(re.fullmatch(release.DEFAULT_CSP_SOURCE,path)),
                             path not in release.ROUTES, path)
        # Never broaden a directive, reintroduce an intersecting wildcard, or
        # remove the ordinary no-form/native-frame protections.
        for fn in (
            lambda x: x["headers"][0].update(source="/(.*)"),
            lambda x: x["headers"][1]["headers"].append(
                {"key":"Content-Security-Policy","value":"default-src 'none'"}),
            lambda x: x["headers"][-1]["headers"][0].update(
                value=x["headers"][-1]["headers"][0]["value"].replace(
                    "frame-src https://challenges.cloudflare.com", "frame-src *")),
            lambda x: x["headers"][-1]["headers"][0].update(
                value=x["headers"][-1]["headers"][0]["value"].replace(
                    "form-action 'none'", "form-action *")),
            lambda x: x["rewrites"].clear(),
        ):
            bad = json.loads(new); fn(bad)
            with self.assertRaises(ValueError):
                release.validate_csp(json.dumps(bad), old)


if __name__ == "__main__":
    result=unittest.main(exit=False)
    if not result.result.wasSuccessful():
        raise SystemExit(1)
    print("TURNSTILE_SUCCESSOR_PASS exact_manifest=1 files=118 static_delta=7 "
          "prior_verifier_unchanged=1 tamper_denied=22 attribute_only_html=4 production_authority=DENY")

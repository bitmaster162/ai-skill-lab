"""Verify the atomic L02 successor (62 routes, live Ahrefs parity, Safety 2026-12-22, R711 RU/EN)."""
from html.parser import HTMLParser
from pathlib import Path
import json
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

import r711_ahrefs_safety_release as release
from diagnostic_intent_release import historical_workspace
import mobile_lang_focus_a11y_release as mobile_child
from adult_analytics_lineage import turnstile_current as turnstile_child

if turnstile_child.active():
    turnstile_child.replay_parent_test("test_r711_ahrefs_safety_release.py")
    raise SystemExit(0)

if mobile_child.active():
    with historical_workspace(mobile_child.PARENT_COMMIT, ["deploy/live", "scripts", "components", "lib", "app", "public", "guides", "data", "docs", "README.md"]) as parent:
        subprocess.run([sys.executable, "-B", "scripts/test_r711_ahrefs_safety_release.py"], cwd=parent, check=True)
    raise SystemExit(0)


class Page(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.canonical = []
        self.alternates = {}
        self.h1 = 0
        self.links = []
        self.ids = set()
        self.feed(raw.decode("utf-8"))

    def handle_starttag(self, name, attrs):
        d = dict(attrs)
        if name == "html":
            self.lang = d.get("lang")
        if name == "h1":
            self.h1 += 1
        if "id" in d:
            self.ids.add(d["id"])
        if name == "a" and "href" in d:
            self.links.append(d["href"])
        if name == "link" and d.get("rel") == "canonical":
            self.canonical.append(d["href"])
        if name == "link" and d.get("rel") == "alternate" and "hreflang" in d:
            self.alternates[d["hreflang"]] = d["href"]


def dates(raw):
    rows = ET.fromstring(raw).findall("{*}url")
    parsed = {urlsplit(row.findtext("{*}loc")).path: row.findtext("{*}lastmod") for row in rows}
    assert len(parsed) == len(rows)
    return parsed


def rejects(origin, mutate):
    with TemporaryDirectory() as tmp:
        live = Path(tmp) / "live"
        shutil.copytree(origin, live)
        mutate(live)
        with patch.object(release, "LIVE", live):
            try:
                release.verify()
            except ValueError:
                return
        raise AssertionError("Tampered fixture was accepted")


manifest = release.verify()
assert manifest["file_count"] == 118
before = dates(release.original("deploy/live/sitemap.xml"))
after = dates((release.LIVE / "sitemap.xml").read_bytes())
assert len(before) == 60 and len(after) == 62
assert after.keys() - before.keys() == release.NEW_ROUTES and before.keys() <= after.keys()
changed_dates = {r for r, d in before.items() if after[r] != d}
assert changed_dates == (release.DEC22_ROUTES - release.NEW_ROUTES), changed_dates
assert all(after[r] == release.DATE for r in release.DEC22_ROUTES)

for route in sorted(release.NEW_ROUTES):
    lang = "en" if route.startswith("/en/") else "ru"
    translated = route.removeprefix("/en") if lang == "en" else "/en" + route
    ru_route = translated if lang == "en" else route
    page = Page((release.LIVE / (route[1:] + ".html")).read_bytes())
    assert page.lang == lang and page.h1 == 1
    assert page.canonical == [release.ORIGIN + route]
    assert page.alternates["ru"] == release.ORIGIN + ru_route
    assert page.alternates["en"] == release.ORIGIN + "/en" + ru_route
    assert page.alternates["x-default"] == release.ORIGIN + ru_route
    assert translated in page.links
    assert ("/en/phuket" if lang == "en" else "/phuket") in page.links
    parsed_links = {(urlsplit(u).scheme, urlsplit(u).netloc, urlsplit(u).path) for u in page.links}
    assert ("https", "www.dot.go.th", "") in parsed_links
    assert ("https", "spa-services.hss.moph.go.th", "/permit/spa/establishment") in parsed_links
    assert ("https", "bitevo.work", "/phuket-ai-workflow") in parsed_links

# Verify live SEO_AHREFS_ONLY_20261216_R1 parity
assert (release.LIVE / "lead-form-runtime.js").read_bytes() == (release.ROOT / "public/lead-form-runtime.js").read_bytes()
assert b"audience=business" in (release.LIVE / "guides/ai-pilot-for-small-business.html").read_bytes()
assert b"audience=business" in (release.LIVE / "en/guides/ai-pilot-for-small-business.html").read_bytes()
assert b"without exposing confidential data or relying on unchecked answers" in (release.LIVE / "en/guides/ai-first-tasks-for-adults.html").read_bytes()

# Verify temporary /diagnostic redirects
vj = json.loads((release.LIVE / "vercel.json").read_text(encoding="utf-8"))
assert vj["redirects"][0] == {"source": "/diagnostic", "destination": "/start?program=diagnostic#application-form", "permanent": False}
assert vj["redirects"][1] == {"source": "/en/diagnostic", "destination": "/en/start?program=diagnostic#application-form", "permanent": False}

# Negative tamper fixtures
for rel in ("phuket-service-legality-check.html", "en/phuket-service-legality-check.html",
            "safety.html", "en/safety.html", "sitemap.xml", "vercel.json", "lead-form-runtime.js"):
    rejects(release.LIVE, lambda live, r=rel: (live / r).write_bytes(b"tampered"))
rejects(release.LIVE, lambda live: (live / "_release.json").write_bytes(release.original("deploy/live/_release.json")))
rejects(release.LIVE, lambda live: (live / "unexpected.html").write_bytes(b""))

# Replay parent release suite on sealed Git parent
with historical_workspace(release.PARENT_COMMIT, ["deploy/live", "scripts", "components", "lib", "app", "public", "guides", "data", "docs", "README.md"]) as parent:
    subprocess.run([sys.executable, "-B", "scripts/test_restored_guides_release.py"], cwd=parent, check=True)

print("R711_AHREFS_SAFETY_RELEASE_PASS routes=62 files=118 tamper_denied=9 parent_replayed=1")

"""Verify the L02 mobile EN/RU switcher, P3 Phuket hotel block, paper focus, S2-09 and LT10 successor."""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import mobile_lang_focus_a11y_release as release
from diagnostic_intent_release import historical_workspace
from adult_analytics_lineage import turnstile_current as turnstile_child

if turnstile_child.active():
    turnstile_child.replay_parent_test("test_mobile_lang_focus_a11y_release.py")
    raise SystemExit(0)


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

# 1. Mobile <=420px EN/RU header rule + paper_focus.patch contrast rule
css = (release.LIVE / "workshop.css").read_text(encoding="utf-8")
src_css = (release.ROOT / "components/workshop/WorkshopShell.module.css").read_text(encoding="utf-8")
assert ".workshopMenuToggle:not(:checked)~.workshopActions>button+a" in css
assert ".workshopPage .paper > .sectionActions > a:not([class]):focus-visible{outline-color:var(--g);outline-offset:3px}" in css
assert css.lower().count("#b9ff3f") == 1
assert ".mobileMenuToggle:not(:checked)~.actions>a:nth-last-child(2)" in src_css
assert ".page .paper > :global(.sectionActions) > a:not([class]):focus-visible{outline-color:var(--paperInk);outline-offset:3px}" in src_css
assert src_css.lower().count("#b9ff3f") == 1

# 2. P3 hotel block on /en/phuket
en_phuket = (release.LIVE / "en/phuket.html").read_text(encoding="utf-8")
assert 'id="phuket-business-title">For hotels and property agencies</h2>' in en_phuket
assert 'href="https://bitevo.work/phuket-ai-workflow"' in en_phuket

# 3. S2-09 /en/start diagnostic session sentence clarity
en_start = (release.LIVE / "en/start.html").read_text(encoding="utf-8")
assert "The diagnostic session is 60 minutes." in en_start
assert "A session is 60 minutes." not in en_start
assert "The diagnostic session is ${sessionDurationMinutes} minutes." in (
    release.ROOT / "components/workshop/WorkshopStart.tsx"
).read_text(encoding="utf-8")

# 4. LT10 RU shared header brand aria-label localized; EN and Universe untouched
for rel in sorted(release.RU_BRAND_FILES):
    text = (release.LIVE / rel).read_text(encoding="utf-8")
    assert text.count('aria-label="AI Skill Lab — На главную"') == 1, rel
    assert 'aria-label="AI Skill Lab — Home"' not in text, rel
for p in sorted(release.LIVE.rglob("*.html")):
    rel = p.relative_to(release.LIVE).as_posix()
    if rel == "en.html" or rel.startswith("en/"):
        if rel == "en/phuket-universe.html":
            continue
        text = p.read_text(encoding="utf-8")
        assert 'aria-label="AI Skill Lab — Home"' in text, rel

# 5. Negative tamper fixtures
for rel in ("workshop.css", "en/phuket.html", "en/start.html", "index.html", "pricing.html"):
    rejects(release.LIVE, lambda live, r=rel: (live / r).write_bytes(b"tampered"))
rejects(release.LIVE, lambda live: (live / "_release.json").write_bytes(release.original("deploy/live/_release.json")))
rejects(release.LIVE, lambda live: (live / "unexpected.html").write_bytes(b""))

# 6. Replay parent release suite on sealed Git parent
with historical_workspace(release.PARENT_COMMIT, ["deploy/live", "scripts", "components", "lib", "app", "public", "guides", "data", "docs", "README.md"]) as parent:
    subprocess.run([sys.executable, "-B", "scripts/test_r711_ahrefs_safety_release.py"], cwd=parent, check=True)

print("MOBILE_LANG_FOCUS_A11Y_RELEASE_PASS files=118 modified=34 ru_brand=30 tamper_denied=7 parent_replayed=1")

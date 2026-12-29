"""Verify the L02 successor: MARK_1224_0320 mobile EN/RU switch + P3 + paper focus + S2-09 + LT10."""
from functools import lru_cache
import json
import re

import r711_ahrefs_safety_release as previous
from guide_donor_release import git, sha

ROOT, LIVE = previous.ROOT, previous.LIVE
PARENT_COMMIT = "2e90555e8d7bdbae781412a4a5c52aabda1986bc"
PARENT_SHA = previous.MANIFEST_SHA
RELEASE_ID = "AISL_MOBILE_LANG_FOCUS_A11Y_R1_20261229"
DATE = "2026-12-29"
ORIGIN = previous.ORIGIN

ADDITIONS = frozenset()
RU_BRAND_FILES = frozenset({
    "about.html",
    "build.html",
    "business.html",
    "certificate.html",
    "challenge.html",
    "curriculum.html",
    "family.html",
    "faq.html",
    "guides.html",
    "guides/ai-first-tasks-for-adults.html",
    "guides/ai-pilot-for-small-business.html",
    "guides/ai-safety-for-kids.html",
    "guides/ai-start-for-adults.html",
    "index.html",
    "kids.html",
    "matcher.html",
    "method.html",
    "parents.html",
    "personal.html",
    "phuket-service-legality-check.html",
    "phuket.html",
    "pricing.html",
    "privacy.html",
    "projects.html",
    "proof.html",
    "safety.html",
    "start.html",
    "studio.html",
    "teens.html",
    "terms.html",
})
MODIFIED_STATIC = RU_BRAND_FILES | frozenset({
    "en/phuket.html",
    "en/start.html",
    "sitemap.xml",
    "workshop.css",
})
DEC29_ROUTES = frozenset({
    "/", "/about", "/build", "/business", "/certificate", "/challenge", "/curriculum",
    "/en/phuket", "/en/start", "/family", "/faq", "/guides",
    "/guides/ai-first-tasks-for-adults", "/guides/ai-pilot-for-small-business",
    "/guides/ai-safety-for-kids", "/guides/ai-start-for-adults",
    "/kids", "/matcher", "/method", "/parents", "/personal",
    "/phuket", "/phuket-service-legality-check", "/pricing", "/privacy",
    "/projects", "/proof", "/safety", "/start", "/studio", "/teens", "/terms",
})
CHANGED = ADDITIONS | MODIFIED_STATIC

MANIFEST_SHA = "ecf17818a6a212e2973ae864d2e6ff1ab448e2dfef552f1ff06bd357915c9029"
PAYLOAD_SHA = "9ea9af243dac08f50735d463f41c066baab1cd27d9adb111e65f748899e7d408"

SOURCE_SHA = {
    "components/workshop/WorkshopShell.tsx": "37af576bb8244d2b42aabfcf1afbf6eae30976255d97b33a02ab8ff7aeb9609e",
    "components/workshop/WorkshopShell.module.css": "aa2f76910830139d6fb3f3e0b4dffabb391cc97877a2b5ab7e939d173d359d6f",
    "components/workshop/WorkshopStart.tsx": "612b1cf7287f24db5c0fca6bbbadc7eab3cad9d4727d37c345783a26b792660e",
    "components/R70BroadsheetHome.tsx": "63ac9c3800771db53c94f7fd0d240138071fd5ce12a889b203e5b0dc8d4c81f2",
    "app/sitemap.ts": "f01693f8fbbbebc9cae6bd1c8e56ab90bf1090e734df39e75ede40d3902dc133",
    "lib/guides.ts": "0bae8a82f4159a0a81e17d8a5e0d687cff28013329b39ca6a2d1a9f48993d6b9",
}


def require(condition, reason):
    if not condition:
        raise ValueError("MOBILE_LANG_FOCUS_A11Y_DENY: " + reason)


@lru_cache(maxsize=None)
def original(path):
    return git("show", f"{PARENT_COMMIT}:{path}")


def active():
    path = LIVE / "_release.json"
    return path.is_file() and sha(path.read_bytes()) == MANIFEST_SHA


def source_sha(rel):
    if rel not in SOURCE_SHA:
        return previous.source_sha(rel)
    path = ROOT / rel
    raw = path.read_bytes()
    require(not path.is_symlink() and b"\r" not in raw.replace(b"\r\n", b"")
            and sha(raw.replace(b"\r\n", b"\n")) == SOURCE_SHA[rel], "source " + rel)
    return SOURCE_SHA[rel]


def verify():
    raw = (LIVE / "_release.json").read_bytes()
    require(sha(raw) == MANIFEST_SHA, "manifest digest")
    git("merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD")
    require((ROOT / "scripts/r711_ahrefs_safety_release.py").read_bytes() == original("scripts/r711_ahrefs_safety_release.py"),
            "historical verifier scripts/r711_ahrefs_safety_release.py")
    for rel in SOURCE_SHA:
        source_sha(rel)
    for rel in ("README.md", "app/(ru)/safety/page.tsx", "app/(en)/en/safety/page.tsx",
                "app/(ru)/phuket-service-legality-check/page.tsx", "app/(en)/en/phuket-service-legality-check/page.tsx",
                "guides/aiskillab/ai-first-tasks-for-adults.en.md", "public/lead-form-runtime.js",
                "data/SITE_A2_YOUTH_POLICY_REVIEW_20261222.json"):
        require((ROOT / rel).read_bytes() == original(rel), "inherited source " + rel)

    manifest = json.loads(raw)
    require(manifest.get("schema") == "ai-skill-lab.static-release.v1"
            and manifest.get("release_id") == RELEASE_ID
            and manifest.get("patch_id") == RELEASE_ID
            and manifest.get("parent_manifest_sha256") == PARENT_SHA
            and manifest.get("file_count") == 118, "manifest identity")
    rows = manifest.get("files")
    require(isinstance(rows, list) and len(rows) == 118, "manifest row count")
    parent = json.loads(original("deploy/live/_release.json"))
    require(sha(original("deploy/live/_release.json")) == PARENT_SHA, "parent manifest sha")
    parent_rows = {item["path"]: (item["size"], item["sha256"]) for item in parent["files"]}
    current_rows = {item["path"]: (item["size"], item["sha256"]) for item in rows}
    require(set(current_rows) == set(parent_rows), "exact preserved 118 fileset")
    diff = {p for p in parent_rows if current_rows[p] != parent_rows[p]}
    require(diff == MODIFIED_STATIC, f"exact modified files diff={sorted(diff)}")
    listing = "".join(f"{r['path']}\t{r['size']}\t{r['sha256']}\n" for r in sorted(rows, key=lambda x: x["path"]))
    require(sha(listing.encode("utf-8")) == PAYLOAD_SHA == manifest.get("payload_sha256"), "payload digest")
    paths = list(LIVE.rglob("*"))
    require(all(not p.is_symlink() for p in paths), "symlink in release")
    actual = {p.relative_to(LIVE).as_posix() for p in paths if p.is_file()}
    require(actual == set(current_rows) | {"_release.json"}, "asset inventory")
    for item in rows:
        p = LIVE / item["path"]
        data = p.read_bytes()
        require(len(data) == item["size"] and sha(data) == item["sha256"], "static " + item["path"])
    return manifest


def static_main_sha(rel):
    verify()
    parts = re.findall(rb'<main id="main".*?</main>', (LIVE / rel).read_bytes(), re.S)
    require(len(parts) == 1, "main " + rel)
    return sha(parts[0])

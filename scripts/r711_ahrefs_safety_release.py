"""Verify the atomic L02 successor: SEO_AHREFS_ONLY parity + Safety 2026-12-22 + bilingual R711."""
from functools import lru_cache
import json
import re

import restored_guides_release as previous
from guide_donor_release import git, sha

ROOT, LIVE = previous.ROOT, previous.LIVE
PARENT_COMMIT = "b76fbcf4c42104a057c80d6a6a59df9d936b039a"
PARENT_SHA = previous.MANIFEST_SHA
RELEASE_ID = "AISL_R711_AHREFS_SAFETY_R1_20261222"
DATE = "2026-12-22"
ORIGIN = previous.ORIGIN

NEW_ROUTES = frozenset({
    "/phuket-service-legality-check",
    "/en/phuket-service-legality-check",
})
ADDITIONS = frozenset({route[1:] + ".html" for route in NEW_ROUTES})
MODIFIED_STATIC = frozenset({
    "en/guides/ai-first-tasks-for-adults.html",
    "guides/ai-pilot-for-small-business.html",
    "en/guides/ai-pilot-for-small-business.html",
    "lead-form-runtime.js",
    "safety.html",
    "en/safety.html",
    "sitemap.xml",
    "llms.txt",
    "vercel.json",
})
CHANGED = ADDITIONS | MODIFIED_STATIC
DEC22_ROUTES = frozenset({
    "/safety",
    "/en/safety",
    "/phuket-service-legality-check",
    "/en/phuket-service-legality-check",
    "/en/guides/ai-first-tasks-for-adults",
    "/guides/ai-pilot-for-small-business",
    "/en/guides/ai-pilot-for-small-business",
})

MANIFEST_SHA = "99023d128b8029026a10b8d0114ac2109875f86b640af78858013d373ea75d0a"
PAYLOAD_SHA = "986632195c748446468be689a0ebf8a8d615285fe86d6c63439bf052f1de2dda"

SOURCE_SHA = {
    "README.md": "9ebb4e79136c5b56fc2c09f12e09f08bd81f022ec3e31bb672d1b046c96373e9",
    "app/sitemap.ts": "0bba8fcf66b23a9a0fefe66a5ccf805e2c95cca4c48e378eac7c9c16bfe169c6",
    "app/(ru)/safety/page.tsx": "a3d6a18c765003556fd9c7684c1220e0c015bbae7a5ead5db1fe0b3489ea8fe4",
    "app/(en)/en/safety/page.tsx": "54a20436a77be75196d64e96902665be6a5faa179c82c537af8504e1e62ba630",
    "app/(ru)/phuket-service-legality-check/page.tsx": "5528fe57108a8696b81b7d7ec960042cd27f99cebb88e99e4948e72b4c153a26",
    "app/(en)/en/phuket-service-legality-check/page.tsx": "73afe8e5d65018fd259dc233257f17240bd16d29546ff67349b238d4694f490a",
    "guides/aiskillab/ai-first-tasks-for-adults.en.md": "3f81a7039d2ceb0be94db697bb8ca0131dfb1e20a5d28291f9677596a156cab1",
    "public/lead-form-runtime.js": "03d8f49bd3015ebe6dbb5a55ce64165775fddb0b37b6e679e1eece0ba31660d6",
    "data/SITE_A2_YOUTH_POLICY_REVIEW_20261222.json": "349c94b5058110163dfed851c17eac6eb9f8a0a1a92f9f7c10558fffffa3d8e2",
    "lib/guides.ts": "c521aae0f550637d341a387327747b8fb2c88e6258e6dbb767088bdb2810c0c2",
}


def require(condition, reason):
    if not condition:
        raise ValueError("R711_AHREFS_SAFETY_DENY: " + reason)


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
    require(not path.is_symlink() and sha(path.read_bytes()) == SOURCE_SHA[rel], "source " + rel)
    return SOURCE_SHA[rel]


def verify():
    raw = (LIVE / "_release.json").read_bytes()
    require(sha(raw) == MANIFEST_SHA, "manifest digest")
    git("merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD")
    require((ROOT / "scripts/restored_guides_release.py").read_bytes() == original("scripts/restored_guides_release.py"),
            "historical verifier scripts/restored_guides_release.py")
    require((ROOT / "data/SITE_A2_YOUTH_POLICY_REVIEW_20261029.json").read_bytes() ==
            original("data/SITE_A2_YOUTH_POLICY_REVIEW_20261029.json"),
            "historical youth policy review 2026-10-29")
    for rel in SOURCE_SHA:
        source_sha(rel)
    for rel in ("guides/aiskillab/ai-pilot-for-small-business.en.md",
                "guides/aiskillab/ai-pilot-for-small-business.ru.md",
                "guides/aiskillab/ai-start-for-adults.en.md",
                "guides/aiskillab/ai-start-for-adults.ru.md",
                "guides/aiskillab/ai-first-tasks-for-adults.ru.md",
                "components/workshop/WorkshopShell.tsx"):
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
    require(set(current_rows) - set(parent_rows) == ADDITIONS and not (set(parent_rows) - set(current_rows)),
            "exact added files")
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

"""Admit only the sealed Matcher retry/ack and ingress receipt successor."""
from functools import lru_cache
from pathlib import Path
import re
import subprocess
import sys

import turnstile_antispam_release as parent
from guide_donor_release import git
from turnstile_antispam_release import (
    DEFAULT_CSP_SOURCE, ROUTES, DATE, ORIGIN, one_csp,
    aggregate, require, rows, sha, unique,
)

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "deploy/live"
PARENT_COMMIT = "308b09f6831a82782fc7a3e8642a5a2dc194c6fb"
PARENT_SHA = "2369907bd89cb99585db577f9af833c0e572ae75e4123f161b11a7c4e64dcf98"
RELEASE_ID = "AISL_TURNSTILE_ANTISPAM_R2_20270101_RC1"
MANIFEST_SHA = "7184b5d4682813c5071f43d2b5a532b69596b35af875ea7c5cda8adf35bc0da4"
PAYLOAD_SHA = "b8307cd9596c564a211bfc4df103b258e02d30f05e5bd4a7642ae338d3487fb9"
CHANGED = frozenset({"matcher-v2.js"})
SOURCE_SHA = {
    **parent.SOURCE_SHA,
    "lib/guides.ts": "05d05382887136e63bdbd229ea452f537b58181ee9bcf7654b469ea39bc9d069",
    "services/lead-ingress/api/lead.js": "99cf8332cf86132c843fb94a75ffdfb2f213213250dde91cbae1c12b6d8507e0",
    "scripts/turnstile_antispam_release.py": "c59749a0a489c2657525e05e544ea38d16b8a6392c6309bfee06759542b477ba",
    "scripts/test_turnstile_r2_browser.py": "31de2a05c6b28261ddf5bdbe45e209607d9b6eb52a9959869436942384ebd3b4",
    "services/lead-ingress/test/turnstile-receipt.test.mjs": "fdcbf08268d276c0d24c781a971c55077122a853ba2ebecc0fb5da76c507d477",
}


def active():
    try:
        return sha((LIVE / "_release.json").read_bytes()) == MANIFEST_SHA
    except OSError:
        return False


def source_sha(rel):
    if rel not in SOURCE_SHA:
        return parent.source_sha(rel)
    p = ROOT / rel
    require(p.is_file() and not p.is_symlink() and sha(p.read_bytes()) == SOURCE_SHA[rel],
            "source bytes: " + rel)
    return SOURCE_SHA[rel]


@lru_cache(maxsize=1)
def parent_manifest():
    raw = git("show", f"{PARENT_COMMIT}:deploy/live/_release.json")
    require(sha(raw) == PARENT_SHA == parent.MANIFEST_SHA, "R1 manifest")
    old = unique(raw)
    require(old["release_id"] == old["patch_id"] == parent.RELEASE_ID and
            old["payload_sha256"] == parent.PAYLOAD_SHA == aggregate(rows(old)), "R1 identity")
    return old


def verify(*, manifest_override=None, static_overrides=None):
    path = LIVE / "_release.json"
    require(not LIVE.is_symlink() and not path.is_symlink(), "release symlink")
    raw = path.read_bytes() if manifest_override is None else manifest_override
    require(sha(raw) == MANIFEST_SHA, "R2 manifest")
    git("merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD")
    old, new = parent_manifest(), unique(raw)
    require(set(old) == set(new) and new["schema"] == old["schema"] and
            new["file_count"] == old["file_count"] == 118 and
            new["release_id"] == new["patch_id"] == RELEASE_ID and
            new["parent_manifest_sha256"] == PARENT_SHA, "R2 identity")
    before, after = rows(old), rows(new)
    require(set(before) == set(after), "R2 file set")
    require({k for k in before if before[k] != after[k]} == CHANGED, "only matcher-v2.js")
    require(aggregate(after) == PAYLOAD_SHA == new["payload_sha256"], "R2 payload")
    files = list(LIVE.rglob("*"))
    require(not any(p.is_symlink() for p in files), "static symlink")
    require({p.relative_to(LIVE).as_posix() for p in files if p.is_file()} ==
            set(after) | {"_release.json"}, "actual file set")
    overrides = static_overrides or {}
    require(set(overrides) <= set(after), "unknown override")
    for rel, expected in after.items():
        data = overrides[rel] if rel in overrides else (LIVE / rel).read_bytes()
        require((len(data), sha(data)) == expected, "static bytes: " + rel)
    for rel in SOURCE_SHA:
        source_sha(rel)
    require((ROOT / "public/lead-form-runtime.js").read_bytes() ==
            (LIVE / "lead-form-runtime.js").read_bytes(), "runtime parity")
    # All HTML and CSP bytes are identical to R1. Keep the pre-Turnstile comparison.
    parent.validate_csp((LIVE / "vercel.json").read_bytes(), parent.original("deploy/live/vercel.json"))
    parent.attribute_only_html_paths()
    return new


def static_main_sha(rel):
    verify()
    parts = re.findall(rb'<main id="main".*?</main>', (LIVE / rel).read_bytes(), re.S)
    require(len(parts) == 1, "single main: " + rel)
    return sha(parts[0])


def replay_parent_test(script):
    verify()
    require(script in {"test_turnstile_antispam_release.py", "test_mobile_lang_focus_a11y_release.py",
                       "test_r711_ahrefs_safety_release.py", "test_restored_guides_release.py"},
            "unexpected inherited test")
    from diagnostic_intent_release import historical_workspace
    # R1 verifies its own original ingress sources and dispatches older test generations.
    paths = ["deploy/live", "scripts", "components", "lib", "app", "public", "guides", "data",
             "docs", "README.md", ".gitattributes", "services/lead-ingress"]
    with historical_workspace(PARENT_COMMIT, paths) as workspace:
        subprocess.run([sys.executable, "-B", "scripts/" + script], cwd=workspace, check=True)

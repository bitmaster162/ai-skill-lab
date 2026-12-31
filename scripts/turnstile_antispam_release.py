"""Exact source-only Turnstile successor; never grants deployment authority."""
from __future__ import annotations
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from functools import lru_cache
from html.parser import HTMLParser
import mobile_lang_focus_a11y_release as parent
from guide_donor_release import git

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "deploy/live"
RELEASE_ID = "AISL_TURNSTILE_ANTISPAM_R1_20261231_DRAFT"
PARENT_COMMIT = "89255981396c5132e9c39044266d49ac1e3f20d3"
PARENT_SHA = "ecf17818a6a212e2973ae864d2e6ff1ab448e2dfef552f1ff06bd357915c9029"
MANIFEST_SHA = "2369907bd89cb99585db577f9af833c0e572ae75e4123f161b11a7c4e64dcf98"
PAYLOAD_SHA = "85564455f301c3deb627aa2892761d1c10e56bb4f3f79697f79a99c055920039"
DATE = parent.DATE  # No content freshness/date or route changes.
ORIGIN = parent.ORIGIN
CHANGED = frozenset({"en/matcher.html", "en/start.html", "lead-form-runtime.js",
                     "matcher-v2.js", "matcher.html", "start.html", "vercel.json"})
ROUTES = frozenset({"/start", "/en/start", "/matcher", "/en/matcher"})
DEFAULT_CSP_SOURCE = "/((?!(?:start|en/start|matcher|en/matcher)$).*)"
CF = "https://challenges.cloudflare.com"
SOURCE_SHA = {
    "lib/guides.ts": "6879bb909b38834dfe70ef8e30a277ca7df92ec0f95f5051ee072e512fe21e77",
    "public/lead-form-runtime.js": "e260c106ff201764ff6b571bcb6a8a0fb8017e391adeb0232c7e0847608b1163",
    "services/lead-ingress/.env.example": "950f349f76a83076338fc016b5d6e254a62ddc163802d5f1d93a1efd80316ef5",
    "services/lead-ingress/api/lead.js": "f77f7fc4d7ec1aeb45a098b6a3be103c656c750ce4cc1d4aa7fece86a7e81914",
    "services/lead-ingress/package.json": "e532a39cd80fcfc9a7e7af4bcc25aa6f6773380932232e403741b474d6fd2470",
    "services/lead-ingress/test/turnstile.test.mjs": "f9063fa2cdf347bb0ca9f6e4d3771b4a7208dd221c38f6d88017bddc03f0db4f",
    "services/lead-ingress/turnstile.js": "704a64bc3e99678d5f41282e47e49d5a9bfb3a97971f85a2d0b2349e2779b127",
}

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def require(ok, reason):
    if not ok:
        raise ValueError("TURNSTILE_SUCCESSOR_DENY: " + reason)

def unique(data):
    def collect(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    return json.loads(data, object_pairs_hook=collect)

@lru_cache(maxsize=None)
def original(rel):
    return git("show", f"{PARENT_COMMIT}:{rel}")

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

def rows(m):
    data = m.get("files")
    require(type(data) is list and len(data) == 118, "118 file rows")
    result = {}
    for row in data:
        require(type(row) is dict and set(row) == {"path", "size", "sha256"}, "row shape")
        rel = row["path"]
        require(type(rel) is str and rel and not rel.startswith("/") and "\\" not in rel
                and ".." not in Path(rel).parts and rel not in result, "row path or duplicate")
        require(type(row["size"]) is int and row["size"] >= 0
                and type(row["sha256"]) is str and re.fullmatch("[0-9a-f]{64}", row["sha256"]), "row fields")
        result[rel] = (row["size"], row["sha256"])
    return result

def aggregate(data):
    return sha("".join(f"{k}\t{v[0]}\t{v[1]}\n" for k, v in sorted(data.items())).encode())

def directives(policy):
    entries = {}
    for item in policy.split(";"):
        values = item.split()
        if not values:
            continue
        require(values[0] not in entries, "duplicate CSP directive")
        entries[values[0]] = values[1:]
    return entries

def one_csp(rule):
    values = [x["value"] for x in rule["headers"] if x["key"].lower() == "content-security-policy"]
    require(len(values) == 1, "exact one policy")
    return values[0]

class Page(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.sitekeys = []
        self.meta_csp = []
        self.feed(raw.decode("utf-8"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-lead-turnstile-sitekey" in a:
            self.sitekeys.append(a["data-lead-turnstile-sitekey"])
        if tag == "meta" and a.get("http-equiv", "").lower() == "content-security-policy":
            self.meta_csp.append(a)

def validate_csp(new_bytes, old_bytes):
    current, old = unique(new_bytes), unique(old_bytes)
    require({k:v for k,v in current.items() if k != "headers"} ==
            {k:v for k,v in old.items() if k != "headers"}, "routing/settings changed")
    h, before = current["headers"], old["headers"]
    require(len(h) == len(before) + 5 and h[1]["source"] == "/(.*)", "header count")
    require(h[1]["headers"] == [r for r in before[0]["headers"]
                               if r["key"].lower() != "content-security-policy"], "glob security headers")
    require(h[0]["source"] == DEFAULT_CSP_SOURCE and len(h[0]["headers"]) == 1
            and one_csp(h[0]) == one_csp(before[0]), "unchanged default CSP")
    require(h[2:len(before)+1] == before[1:], "unrelated route headers")
    scoped = h[len(before)+1:]
    require({x["source"] for x in scoped} == ROUTES and len(scoped) == 4, "exact scoped routes")
    base = directives(one_csp(before[0]))
    for rule in scoped:
        d = directives(one_csp(rule))
        require(not re.fullmatch(DEFAULT_CSP_SOURCE, rule["source"]), "CSP overlap")
        require(d["frame-src"] == [CF] and CF in d["script-src"], "CF frame/script")
        require(set(d) == set(base), "CSP directive set drift")
        # The scoped policy permits only the challenge origin plus self and pinned hashes.
        require(all(v == "'self'" or v == CF or re.fullmatch(r"'sha256-[A-Za-z0-9+/=]+'", v)
                    for v in d["script-src"]), "CSP script relaxation")
        for k in d:
            if k not in ("script-src", "frame-src"):
                require(d[k] == base[k], "unrelated directive " + k)
    return True

def attribute_only_html_paths(*, overrides=None):
    """Bind the SEO freshness decision to four exact attribute-only changes."""
    html = frozenset(k for k in CHANGED if k.endswith(".html"))
    require(html == frozenset({"en/matcher.html", "en/start.html", "matcher.html", "start.html"}),
            "exact four attribute-only HTML paths")
    overrides = overrides or {}
    require(set(overrides) <= html, "unknown HTML override")
    for rel in html:
        data = overrides[rel] if rel in overrides else (LIVE/rel).read_bytes()
        clean, count = re.subn(rb' data-lead-turnstile-sitekey="[^"]+"', b'', data)
        require(count == 1 and clean == original("deploy/live/"+rel),
                "non-attribute HTML change: " + rel)
    return frozenset("deploy/live/"+rel for rel in html)


def verify(*, manifest_override=None, static_overrides=None):
    raw = (LIVE / "_release.json").read_bytes() if manifest_override is None else manifest_override
    require(sha(raw) == MANIFEST_SHA, "manifest digest")
    m = unique(raw)
    git("merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD")
    old_raw = original("deploy/live/_release.json")
    require(sha(old_raw) == PARENT_SHA == parent.MANIFEST_SHA, "sealed parent manifest")
    old = unique(old_raw)
    require(old["release_id"] == old["patch_id"] == parent.RELEASE_ID, "parent identity")
    require(set(m) == set(old) and m["release_id"] == m["patch_id"] == RELEASE_ID and
            m["parent_manifest_sha256"] == PARENT_SHA and m["schema"] == old["schema"] and
            m["file_count"] == 118, "successor identity")
    prior, current = rows(old), rows(m)
    require(set(prior) == set(current), "fileset drift")
    require(aggregate(prior) == parent.PAYLOAD_SHA == old["payload_sha256"], "parent payload")
    require(aggregate(current) == PAYLOAD_SHA == m["payload_sha256"], "candidate payload")
    require({k for k in current if prior[k] != current[k]} == CHANGED, "exact seven static deltas")
    files = list(LIVE.rglob("*"))
    require(not any(p.is_symlink() for p in files), "symlink")
    require({p.relative_to(LIVE).as_posix() for p in files if p.is_file()} ==
            set(current) | {"_release.json"}, "actual fileset")
    ov = static_overrides or {}
    require(set(ov) <= set(current), "unknown override")
    for k, (size, digest) in current.items():
        raw_file = ov[k] if k in ov else (LIVE / k).read_bytes()
        require(len(raw_file) == size and sha(raw_file) == digest, "static bytes: " + k)
    for rel in SOURCE_SHA:
        source_sha(rel)
    require((ROOT/"public/lead-form-runtime.js").read_bytes() ==
            (LIVE/"lead-form-runtime.js").read_bytes(), "public runtime parity")
    require((ROOT/"scripts/mobile_lang_focus_a11y_release.py").read_bytes() ==
            original("scripts/mobile_lang_focus_a11y_release.py"), "historical verifier preserved")
    validate_csp((LIVE/"vercel.json").read_bytes(), original("deploy/live/vercel.json"))
    keys = set()
    for route in ROUTES:
        page = Page((LIVE/(route.lstrip("/")+".html")).read_bytes())
        require(len(page.sitekeys) == 1 and bool(page.sitekeys[0]) and not page.meta_csp,
                "one public sitekey; no duplicate meta CSP")
        keys.add(page.sitekeys[0])
    require(len(keys) == 1, "same public sitekey")
    attribute_only_html_paths()
    return m

def static_main_sha(rel):
    verify()
    parts = re.findall(rb'<main id="main".*?</main>', (LIVE/rel).read_bytes(), re.S)
    require(len(parts) == 1, "single main: "+rel)
    return sha(parts[0])

def replay_parent_test(script):
    """Execute exact original predecessor test instead of modifying its historical pins."""
    verify()
    require(script in {"test_mobile_lang_focus_a11y_release.py",
                       "test_r711_ahrefs_safety_release.py",
                       "test_restored_guides_release.py"}, "unexpected inherited test")
    from diagnostic_intent_release import historical_workspace
    with historical_workspace(PARENT_COMMIT, ["deploy/live","scripts","components","lib","app",
            "public","guides","data","docs","README.md",".gitattributes"]) as workspace:
        subprocess.run([sys.executable,"-B","scripts/"+script],cwd=workspace,check=True)

"""Create-only diagnostic alias candidate; never writes deploy/live."""
import hashlib
import json
from pathlib import Path
import shutil
from prepare_phuket_universe_static_r1 import verify_manifest, payload_digest, file_index

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "deploy/live"
RELEASE = "AISL_DIAGNOSTIC_ALIAS_CANDIDATE_R1_20261210"
PARENT = "66c02d9bda23b0424330596b6e74a14576be0259d31f4e1b5a5f8ba07cb251d5"
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def prepare(out):
    require(not out.exists(), "candidate already exists")
    require(out.resolve() == ROOT / "deploy/preview" / RELEASE, "unsafe output")
    raw = (LIVE / "_release.json").read_bytes()
    require(sha(raw) == PARENT, "parent manifest")
    paths = list(LIVE.rglob("*"))
    require(not LIVE.is_symlink() and not any(p.is_symlink() for p in paths), "symlink")
    assets = {p.relative_to(LIVE).as_posix(): p.read_bytes() for p in paths if p.is_file() and p.name != "_release.json"}
    parent = verify_manifest(assets, raw)
    config = json.loads(assets["vercel.json"])
    aliases = [{"source": s+"/diagnostic", "destination": s+"/start?program=diagnostic#application-form", "permanent": False} for s in ("", "/en")]
    require(not any(r["source"] in {a["source"] for a in aliases} for r in config["redirects"]), "alias already exists")
    config["redirects"] = aliases + config["redirects"]
    assets["vercel.json"] = (json.dumps(config, indent=2, ensure_ascii=False)+"\n").encode()
    rows = file_index(assets)
    manifest = dict(parent, release_id=RELEASE, patch_id=RELEASE, parent_manifest_sha256=PARENT, files=rows, file_count=len(rows), payload_sha256=payload_digest(rows))
    result = (json.dumps(manifest, indent=2, sort_keys=True)+"\n").encode()
    verify_manifest(assets, result)
    require({r["path"] for r in rows if r not in parent["files"]} == {"vercel.json"}, "unexpected delta")
    out.mkdir(parents=True, exist_ok=False)
    for name, data in assets.items():
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (out / "_release.json").write_bytes(result)
    verify_manifest({p.relative_to(out).as_posix():p.read_bytes() for p in out.rglob("*") if p.is_file() and p.name != "_release.json"}, result)
    return out

if __name__ == "__main__":
    print(prepare(ROOT / "deploy/preview" / RELEASE))

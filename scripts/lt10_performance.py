"""Verify exact redirect-only byte growth against captured prior production."""
import hashlib
import json
from pathlib import Path

from guide_route_admission import LT10_RELEASE_ID, pilot_snapshot_routes

PARENT_SHA = "c70f71cc58d4977b82600adf5b12db773606542573d28ad309cde4ad39d94799"
PARENT_PAYLOAD = "adfb99a562c0961e885adc58ec14532d9493f1b575f515e196ff7eb9b4782760"
REVIEWED_GUIDES_SHA = "66c02d9bda23b0424330596b6e74a14576be0259d31f4e1b5a5f8ba07cb251d5"
PARENT_NONFONT = 1397383
REDIRECT_CONFIG_GROWTH = 278
REDIRECTS = [
    {"source": "/diagnostic", "destination": "/start?program=diagnostic#application-form", "permanent": False},
    {"source": "/en/diagnostic", "destination": "/en/start?program=diagnostic#application-form", "permanent": False},
]


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(root: Path) -> int:
    live = root / "deploy/live"
    release = json.loads((live / "_release.json").read_bytes())
    if release.get("release_id") != LT10_RELEASE_ID or pilot_snapshot_routes(live) is None:
        raise ValueError("LT10_PERFORMANCE_DENY current release seal")
    if release.get("parent_manifest_sha256") != PARENT_SHA:
        raise ValueError("LT10_PERFORMANCE_DENY parent pointer")
    config_raw = (live / "vercel.json").read_bytes()
    config = json.loads(config_raw)
    if config["redirects"][:2] != REDIRECTS:
        raise ValueError("LT10_PERFORMANCE_DENY expected diagnostic redirects")
    config["redirects"] = config["redirects"][2:]
    parent_config = encoded(config)
    if len(config_raw) - len(parent_config) != REDIRECT_CONFIG_GROWTH:
        raise ValueError("LT10_PERFORMANCE_DENY configuration growth")

    rows = [{**r, "size": len(parent_config), "sha256": sha(parent_config)}
            if r["path"] == "vercel.json" else r for r in release["files"]]
    parent_id = "AISL_BUSINESS_PILOT_AUDIENCE_PREVIEW_" + PARENT_PAYLOAD
    parent = dict(release, release_id=parent_id, patch_id=parent_id,
                  parent_manifest_sha256=REVIEWED_GUIDES_SHA, payload_sha256=PARENT_PAYLOAD, files=rows)
    if sha(encoded(parent)) != PARENT_SHA:
        raise ValueError("LT10_PERFORMANCE_DENY previous full manifest differs")
    nonfont = sum(row["size"] for row in rows if not row["path"].endswith(".woff2"))
    if nonfont != PARENT_NONFONT:
        raise ValueError("LT10_PERFORMANCE_DENY previous non-font total")
    return nonfont + REDIRECT_CONFIG_GROWTH

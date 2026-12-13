"""Use archived guide suites only after verifying the exact LT-10 live seal."""
import json

from diagnostic_intent_release import historical_workspace
from guide_route_admission import LT10_RELEASE_ID
from lt10_performance import verify as verify_lt10
import restored_guides_release as restored

RESTORED_COMMIT = "11338726159b8c0d7e6b9e6d39bec856744f419f"


def on_verified_lt10():
    path = restored.LIVE / "_release.json"
    if not path.is_file() or json.loads(path.read_bytes()).get("release_id") != LT10_RELEASE_ID:
        return False
    verify_lt10(restored.ROOT)
    raw = restored.git("show", f"{RESTORED_COMMIT}:deploy/live/_release.json")
    if restored.sha(raw) != restored.MANIFEST_SHA:
        raise ValueError("LT10 restored guide archive seal mismatch")
    restored.git("merge-base", "--is-ancestor", RESTORED_COMMIT, "HEAD")
    return True


def restored_workspace():
    return historical_workspace(RESTORED_COMMIT,
                                ["deploy/live", "scripts", "app", "components", "guides",
                                 "lib", "public", "README.md"])

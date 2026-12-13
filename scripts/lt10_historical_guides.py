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


def verified_intent_runtime_pair(root):
    """The shipped static form adds only the sealed diagnostic intent adapter."""
    base = (root / "public/lead-form-runtime.js").read_bytes()
    deployed = (root / "deploy/live/lead-form-runtime.js").read_bytes()
    return (restored.sha(base) == "cb0582dcccfb813112b06c70f9ab2638586af346383f2f9c919e4bea94b1cc17"
            and deployed.startswith(base)
            and restored.sha(deployed[len(base):])
                == "248e5d9410ace6ad72142983ac15f0fe36decbdcc10b40938b147a71a51eff1d")

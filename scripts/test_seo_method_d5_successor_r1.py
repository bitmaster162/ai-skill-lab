"""Negative fixtures for exact, draft-only method D5 successor."""
from pathlib import Path
import json
from seo_method_d5_successor_r1 import CandidateDeny, verified_source_main, SOURCES, FOLDER, ARCHIVE_SHA

ROOT = Path(__file__).resolve().parents[1]
from seo_method_static_release_profile_r1 import active as new_active, verify as new_verify, SuccessorDeny, SOURCE_SHA, BUNDLE
from adult_analytics_lineage import current_release
adult = current_release()
from guide_route_admission import LT10_RELEASE_ID
lt10 = json.loads((ROOT / "deploy/live/_release.json").read_bytes()).get("release_id") == LT10_RELEASE_ID
archived_sources = {}
if lt10:
 from lt10_performance import verify as verify_lt10
 from guide_donor_release import old_method_source
 verify_lt10(ROOT)
 archived_sources = old_method_source()

if new_active() or adult.active() or lt10:
 if adult.active(): adult.verify()
 method_is_live = new_active()
 def archive_check(**kwargs):
  overrides = kwargs.pop("source_overrides", {})
  return new_verify(require_live=method_is_live, source_overrides={**archived_sources, **overrides}, **kwargs)
 result=archive_check()
 assert result["file_count"]==108 and result["production_authority"] is False
 denied_new=0
 for source_path in SOURCE_SHA:
  original=archived_sources.get(source_path) or (ROOT/source_path).read_bytes()
  wrong=original.replace(b"method-example",b"method-changed",1)
  assert wrong!=original
  try:archive_check(source_overrides={source_path:wrong})
  except SuccessorDeny as e:
   assert "SOURCE_SHA" in str(e);denied_new+=1
  else:raise AssertionError("new release source tamper accepted")
 blob=(BUNDLE/"review.zip").read_bytes()
 for wrong in (blob[:-1]+bytes([blob[-1]^1]),blob[:-1]):
  try:archive_check(archive_override=wrong)
  except SuccessorDeny as e:
   assert "ARCHIVE_SHA" in str(e);denied_new+=1
  else:raise AssertionError("new release archive tamper accepted")
 assert denied_new==4
 if lt10:
  assert result["status"] == "CANDIDATE_VALIDATED_NOT_ADMITTED"
  print("SEO_METHOD_D5_EXACT_SUCCESSOR=PASS sources=2 full_static=108 fail_closed_fixtures=4 historical_only=TRUE approval=NONE")
 else:
  print("SEO_METHOD_D5_EXACT_SUCCESSOR=PASS sources=2 full_static=108 fail_closed_fixtures=4 promoted=SHA_BOUND approval=NONE")
 raise SystemExit(0)
approved = verified_source_main(ROOT)
assert set(approved) == set(SOURCES)
for rel, expected in approved.items():
    assert expected == SOURCES[rel][2]

denied = 0
for name in SOURCES:
    source_path = ROOT / SOURCES[name][0]
    wrong = source_path.read_bytes().replace(b"method-example", b"method-changed", 1)
    assert wrong != source_path.read_bytes()
    try:
        verified_source_main(ROOT, sources_override={name: wrong})
    except CandidateDeny as e:
        assert "SOURCE_SHA" in str(e)
        denied += 1
    else:
        raise AssertionError("Modified source passed " + name)

archive = (ROOT / FOLDER / "review.zip").read_bytes()
assert len(archive) > 1000 and ARCHIVE_SHA
for wrong in (archive[:-1] + bytes([archive[-1] ^ 1]), archive[:-1]):
    try:
        verified_source_main(ROOT, zip_override=wrong)
    except CandidateDeny as e:
        assert "ARCHIVE_SHA" in str(e)
        denied += 1
    else:
        raise AssertionError("Modified archive passed")
assert denied == 4
print("SEO_METHOD_D5_EXACT_SUCCESSOR=PASS sources=2 full_static=108 fail_closed_fixtures=4 old_release=IMMUTABLE approval=NONE")

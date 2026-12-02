# AI Skill Lab - offline quickstart

This supplement leaves the release-pinned README.md unchanged. It is a local
verification guide, not release authority. See [README.md](README.md) for the
full release QA procedure and operating boundaries.

## First local verification

For a first local check, use a full Git checkout (not a source-only ZIP), with
Git, Python and Node.js on PATH. The required CI uses Python 3.12 and Node.js 22.
Keep the checked-in release payload intact. From the repository root, the
following checks need no npm dependency installation, environment file,
credentials, receiver configuration or running server:

```bash
python -B scripts/check_preflight_safety.py
python -B scripts/check_static_release.py
python -B scripts/check_contact_funnel.py
node scripts/check_matcher_runtime.mjs
node scripts/check_start_runtime.mjs
node scripts/check_public_form_runtime.mjs
```

The first three verify the release-check contract, static routes and contact
links. The last three exercise the bilingual matcher, copied application brief
and form behavior in offline fixtures. Network responses in the form/matcher
fixtures are mocked; no real application or message is sent. Each command
should exit successfully and print its PASS marker. A nonzero exit is a
review blocker, not a reason to regenerate a pinned release or skip a gate.

This is a bounded smoke check, not full release QA, a visual browser review,
or proof of live receiver delivery. For the full repository checks, use the
locked install and release preflight below. Do not use these smoke commands
as authority to deploy, enable a form, contact a learner or change production
configuration.

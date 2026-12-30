# Release Candidate: R711 `/phuket-service-legality-check` (`2026-12-22`)

Status: **`RELEASE_HOLD` — DRAFT CANDIDATE ONLY (NOT ADMITTED, NOT DEPLOYED)**

Isolated candidate package built from `PUB_PACK_PHUKET_LEGALITY_R711_20261129` and article `Как проверить легальность сервиса на Пхукете (R711)` without modifying `deploy/live/`, sealed historical release manifests, or existing CI pins (`origin/main` `b76fbcf4`, `AISL_RESTORED_GUIDES_R1_20261122`).

## Contents

- `phuket-service-legality-check.html` — production-ready Workshop static HTML (`lang="ru"`, Title 59 chars, Meta Description 142 chars, 1× `<h1>`, 5× `<h2>`, 5 tags, direct `dot.go.th` + `esvcs.dot.go.th` + verified MOPH HSS `spa-services.hss.moph.go.th/permit/spa/establishment`, mobile table + copyable `<pre><code>` template replacing `_____`, CTAs to `/phuket` and `bitevo.work/phuket-ai-workflow` `15 000 THB`, `EducationalOrganization` + `Article` + `BreadcrumbList` JSON-LD, zero inline `style=`).
- `page.tsx` — matching Next.js App Router overlay (`app/(ru)/phuket-service-legality-check/page.tsx`).
- `R711_RELEASE_MANIFEST.json` — SHA-256 digests, byte sizes, JSON-LD CSP hashes, sitemap entry, and `116/116` live-vs-`main` diff summary (`SEO_AHREFS_ONLY_20261216_R1`).
- `build_r711.py` / `verify_r711.py` — reproducible LF/UTF-8 generator and offline assertion suite.

## Live Parity & Promotion Gates (`HOLD D02`)

1. **Live vs `main` (`116/116` paths match, `5` manifest diffs):** `en/guides/ai-first-tasks-for-adults.html`, `en/guides/ai-pilot-for-small-business.html`, `guides/ai-pilot-for-small-business.html`, `lead-form-runtime.js`, plus non-HTTP `vercel.json`. All 4 guide route pairs (8 HTML files) from PR `#238` return HTTP 200 on live.
2. **Route admission & language parity:** `next-renderer-language-parity.yml` enforces `ru == en == expected_per_locale`. Owner must decide whether to add an EN counterpart `/en/phuket-service-legality-check` or explicitly admit a RU-only exception in `scripts/guide_route_admission.py` and the workflow before promoting into `deploy/live/` and `app/`.
3. **Final release gate:** explicit Robert approval required before merge or production deployment (`RELEASE_HOLD`).

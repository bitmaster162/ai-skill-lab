# `YOUTH_POLICY_STALE` CI Gate Note — Draft PR #300 (`L02 R711`)

- **Date:** `2026-12-22 ICT`
- **PR:** `#300` (`feat/l02-r711-phuket-service-legality-check-20261222`)
- **CI Checks on Commit `0d296ec`:**
  - `language-parity`: `SUCCESS`
  - `CodeQL` (`actions`, `javascript-typescript`, `python`): `SUCCESS`
  - `Vercel`: `SUCCESS`
  - `static-release`: `FAILURE` — **sole cause:** repo-wide calendar timer in `scripts/check_youth_policy_freshness.py`:
    `YOUTH_POLICY_STALE app/safety/page.tsx verified=2026-10-29 age_days=54 max=30`

## Live Source URL Check (`2026-12-22 ICT`, read-only HTTP `GET`)

| Source URL | HTTP Status | Final Resolved URL | Note |
|---|---:|---|---|
| `https://help.openai.com/en/articles/8313401` | `200` | `https://help.openai.com/en/articles/8313401-is-chatgpt-safe-for-all-ages` | Reachable; slug resolved cleanly |
| `https://help.openai.com/en/articles/12315553-parental-controls-on-chatgpt-faq/` | `200` | `https://help.openai.com/en/articles/12315553-managing-parental-controls-in-chatgpt` | Reachable; **canonical slug updated** |

## Scope Decision (Why `app/safety/page.tsx` and `deploy/live/safety.html` Were NOT Modified Here)

- Per `RELEASE_HOLD` and strict scope isolation of `PR #300` (`docs/release-candidates/phuket-service-legality-check-r711-20261222/` only), this PR does **not** alter `app/safety/page.tsx` or sealed `deploy/live/safety.html`.
- Refreshing the `verified` date stamp (`2026-10-29` -> `2026-12-22`) and confirming the updated OpenAI parental-controls slug (`12315553-managing-parental-controls-in-chatgpt`) belongs in **Robert's single atomic successor release** alongside `SEO_AHREFS_ONLY_20261216_R1` and `R711` RU/EN publication.
- No CI workflow or freshness threshold (`max=30`) was weakened or bypassed.

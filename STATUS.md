# STATUS

Health Insurance Basics for Healthcare Workers — Asdale Dynamics, LLC

## What was built

A beginner manual on health insurance for healthcare workers (nurses, aides,
techs, and similar roles), in plain English, step by step, education only.

Structure:
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` — project overview, credits Asdale Dynamics, LLC, education-only disclaimer
- `docs/` — Markdown manual:
  - `index.md` — start here, employer and marketplace enrollment
  - `plans.md` — HMO, PPO, EPO, POS, HDHP, how to compare, enrollment timing
  - `claims.md` — how claims work, EOBs, filing yourself, denied claims, checklist
  - `appeals.md` — internal and external appeals, step-by-step, urgent cases, tips
  - `terms.md` — key terms glossary in plain English with quick-reference table
  - `claim-tracker.md` — printable claim-tracking worksheet (claim log, denials/appeals log, YTD totals)
- `site/` — static HTML version of the same manual:
  - `index.html`, `plans.html`, `claims.html`, `appeals.html`, `terms.html`, `claim-tracker.html`
  - `css/style.css` — responsive styles with print stylesheet
  - `js/script.js` — dependency-free nav highlighting and print button
- `STATUS.md` — this file

No `.github/workflows` files, no secrets, no API keys, no personal data.

## How to run it

Open any file in `site/` directly in a web browser (no build step, no server required):

- `site/index.html` — start here
- `site/plans.html` — plan types
- `site/claims.html` — claims and EOBs
- `site/appeals.html` — denied-claim appeals
- `site/terms.html` — key terms glossary
- `site/claim-tracker.html` — printable claim tracker (File → Print; print stylesheet hides header/nav/footer and removes input borders)

The Markdown source in `docs/` can be read in any text editor or Markdown viewer.

## Verification results

- Custom Python validator (html.parser): all 6 HTML files parse with no unclosed or mismatched tags
- All internal `href` links resolve to existing files
- CSS braces balanced
- `LICENSE` contains the exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` credits Asdale Dynamics, LLC
- Sanity scan for secret-like patterns (sk-, AKIA, api_key, secret, password, token): none found

No lint/type/test tooling was configured for this static site (no package.json, no build step), so verification is the HTML/link/CSS/LICENSE/README checks above.

## Known gaps

- No automated HTML linting (no htmlhint/tidy installed; validated with Python html.parser instead)
- Pages are standalone HTML files; no shared build system or sitemap (static, intended for local-first use or simple hosting)
- Content is education only and U.S.-centric (employer plans, HealthCare.gov, Medicare, Medicaid); not medical or insurance advice
- Claim tracker is a printable PDF-style worksheet in HTML; no data persistence or calculations

## Credit

Created and published by Asdale Dynamics, LLC (Indiana, formed Oct 2026).
More plain-English guides: https://dylanasdale.github.io

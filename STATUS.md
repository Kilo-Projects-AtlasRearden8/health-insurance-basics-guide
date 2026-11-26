# STATUS

Health Insurance Basics for Healthcare Workers — Asdale Dynamics, LLC

## What was built

A beginner manual on health insurance for healthcare workers (nurses, aides,
techs, and similar roles), in plain English, step by step, education only.

Structure:
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` — polished project overview, credits Asdale Dynamics, LLC, education-only disclaimer, style principles, contents table, how to print the worksheet
- `docs/` — Markdown manual:
  - `index.md` — start here, warmer welcome, employer and marketplace enrollment
  - `plans.md` — HMO, PPO, EPO, POS, HDHP; how to compare; enrollment timing; leaving or changing jobs (COBRA)
  - `claims.md` — how claims work, EOBs, filing yourself, denied claims, checklist
  - `appeals.md` — internal and external appeals, step by step, urgent cases, tips
  - `terms.md` — key terms glossary in plain English with quick-reference table
  - `claim-tracker.md` — printable claim-tracking worksheet (coverage glance, claim log, denials/appeals log, YTD totals, tips)
- `site/` — static HTML version of the same manual:
  - `index.html`, `plans.html`, `claims.html`, `appeals.html`, `terms.html`, `claim-tracker.html`
  - `css/style.css` — responsive styles with print stylesheet
  - `js/script.js` — dependency-free nav highlighting and print button
- `scripts/validate_guide.py` — reproducible checks (HTML structure, internal links, CSS braces, LICENSE line, README credit, secret scan)
- `STATUS.md` — this file

No `.github/workflows` files, no secrets, no API keys, no personal data.

## How to run it

Open any file in `site/` directly in a web browser (no build step, no server, no internet required):

- `site/index.html` — start here
- `site/plans.html` — plan types
- `site/claims.html` — claims and EOBs
- `site/appeals.html` — denied-claim appeals
- `site/terms.html` — key terms glossary
- `site/claim-tracker.html` — printable claim tracker (File → Print; print stylesheet hides header/nav/footer and removes input borders; can also be filled in on screen)

The Markdown source in `docs/` can be read in any text editor or Markdown viewer.

Run the reproducible checks:

```
python3 scripts/validate_guide.py
```

## Verification results

`python3 scripts/validate_guide.py` → VALIDATION PASSED:

- 6 HTML files parse with no unclosed or mismatched tags
- All internal `href` links resolve to existing files
- CSS braces balanced
- `LICENSE` contains the exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` credits Asdale Dynamics, LLC
- Secret scan (`sk-`, `AKIA`, `api_key`, `password=`, `secret=`, `token=` patterns): none found

No lint/type/test tooling was configured for this static site (no package.json, no build step), so verification is the reproducible checks above.

## Known gaps

- No automated HTML linting tool installed; validated with Python html.parser via `scripts/validate_guide.py`
- Pages are standalone HTML files; no shared build system or sitemap (static, intended for local-first use or simple hosting)
- Content is education only and U.S.-centric (employer plans, HealthCare.gov, Medicare, Medicaid, COBRA); not medical or insurance advice
- Claim tracker is a printable/fillable worksheet in HTML; no data persistence or calculations

## Credit

Created and published by Asdale Dynamics, LLC (Indiana, formed Oct 2026).
More plain-English guides: https://dylanasdale.github.io

# Montana state page

Live: https://medcaredemo.online/medcare/states/medical-billing-montana/ (post 412443, public)

Built from the content doc "Medical Billing Services in Montana". The copy is the doc's own text.

## Rebuild / deploy
- `python3 tools/build_mt.py` writes `build/mt_data.json`.
- `python3 tools/deploy_mt.py --public` (or `--password PW`) backs up the current version, writes the data and the Yoast meta, then runs `new-york/tools/touch.py`.
- It reuses Maine's banner card, button and icon helpers (`maine/tools/build_me.py`).

## Sections (background)
| # | Section | Layout | Background |
|---|---------|--------|------------|
| 1 | Hero: copy and audit form (white box) | California d8ac86e | banner image |
| 2 | KPIs (3) | California ad92569 | white |
| 3 | Montana Medicaid Without Managed Care Plans: 2 H3s and illustration 387073 | new (BH row classes) | LightGreenBackground |
| 4 | 12 Months to Get a Claim Right: 3 icon points and illustration 412111 | new | white |
| 5 | Keep Montana Claims Inside the 12-Month Window | Maine banner card | #f8f8f8 |
| 6 | BCBSMT and the State Plan: white panel with 3 numbered rows | new | AzureMist |
| 7 | Our Specialties | California ce0a3b8 | white |
| 8 | Commercial Payment and Audit Rules: umbrella illustration 390015 on the left, 2 H3s | Texas d024879, reversed | LightGreenBackground |
| 9 | EHR carousel | Texas 57e694b | DeepSkyBlue |
| 10 | Workers' Comp: illustration 386993, H3 and fee-schedule list | Texas 0d893b1 | #f8f8f8 |
| 11 | Medical Billing Across Montana's Frontier: 3 region cards | new | AzureMist |
| 12-13 | Testimonials, FAQ (6) with the hidden external-link script (`mt-links`) | California 5f5a6aed, d303d44 | white |

## Notes
- No hero button: the audit form is the banner CTA, as on Oklahoma and Maine.
- The doc has no bottom CTA text, so the page ends with the FAQ.
- The FAQ typo "BSBSMT" was corrected to "BCBSMT".
- No Montana banner or thumbnail is in the Media Library yet: the hero uses placeholder 376853 (`MT_HERO`), and `MT_THUMB` is None.
- Illustrations are existing site images chosen to match the doc screenshots.

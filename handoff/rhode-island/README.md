# Rhode Island state page

Live: https://medcaredemo.online/medcare/states/medical-billing-rhode-island/ (post 412514, public)

Built from the content doc "Medical Billing Services in Rhode Island". The copy is the doc's own text, and the screenshots set the layouts.

## Rebuild / deploy
- `python3 tools/build_ri.py` writes `build/ri_data.json`. It reuses the Maine, New Hampshire and South Dakota helpers.
- `python3 tools/deploy_ri.py --public` (or `--password PW`) deploys.

## Sections (background)
| # | Section | Background |
|---|---------|------------|
| 1 | Hero: copy and audit form (California d8ac86e) | banner image |
| 2 | Billing Calendar: legend, then 7 deadline rows (number badge colour-coded by phase, timeline dot, card with an "Our action" strip) | white |
| 3 | Open-claims CTA bar, linking to /contact/ as in the doc | #f8f8f8 |
| 4 | Prior Authorization pilot (header text full width): order / commercial / Medicaid table with pills and if/unless notes, then the Medicaid-limits note and its link | AzureMist |
| 5-6 | 18-Month Window Runs Both Ways: 2 compare cards, then the takebacks banner card (Review My Takebacks) inside the same section | white |
| 7 | Payer Mix: 3 icon rows and doctor image 412474 | #f8f8f8 |
| 8 | Billing and Coding Services: 9 numbered cards and the Get a Rhode Island Billing Quote bar | AzureMist |
| 9 | Primary Care / Behavioral Health / CHC: 3 pastel cards | white |
| 10 | Areas We Serve (header text full width): town chips and the Massachusetts border note | #f8f8f8 |
| 11 | Why Choose: 8-item check list, illustration and the left-aligned Book a Rhode Island Billing Review button (links to /contact/, as in the doc) | white |
| 12 | How It Works: 3 steps on a line, equal-height boxes | LightGreenBackground |
| 13-15 | Testimonials, FAQ (6), bottom CTA (Texas b7c86b8): Schedule a Consultation, `ri-links` | white, white, #f8f8f8 |

## Notes
- No hero buttons: the audit form is the banner CTA, as on the other state pages.
- The doc's town list is used verbatim. It reads "Greenwich" and "Kingstown"; the screenshot shows East Greenwich and North/South Kingstown.
- The county groupings and the "39 / 5" counters in the areas screenshot are not in the doc text, so they were left out.
- Eyebrow labels, the calendar legend and the "Our action" tags follow the screenshot design.
- No Rhode Island banner or thumbnail yet: the hero uses placeholder 376853 (`RI_HERO`).

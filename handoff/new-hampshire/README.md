# New Hampshire state page

Live: https://medcaredemo.online/medcare/states/medical-billing-new-hampshire/ (post 412452, public)

Built from the content doc "Medical Billing Services in New Hampshire". The copy is the doc's own text. The screenshots set only the layouts: where a screenshot shows wording or numbers that aren't in the doc, the doc wins.

## Rebuild / deploy
- `python3 tools/build_nh.py` writes `build/nh_data.json`. It reuses Maine's banner, button and icon helpers.
- `python3 tools/deploy_nh.py --public` (or `--password PW`) deploys.

## Sections (background)
| # | Section | Background |
|---|---------|------------|
| 1 | Hero: copy and audit form (California d8ac86e) | banner image |
| 2 | 4 stats strip | white |
| 3 | 1.5% a Month bar and the Check My Late Claim button | AzureMist |
| 4 | Where NH Practices Lose Claim Revenue: 5 numbered cards (California 242f0fb) | white |
| 5 | End-to-End Services: 9 pastel cards | #f8f8f8 |
| 6 | Payers We Bill: 3 icon rows and doctor image 412373 | AzureMist |
| 7 | Deadline table as 6 cards and a CTA card | DeepSkyBlue |
| 8 | NH Medicaid Care Management: 5-step timeline | white |
| 9 | Rural Health Clinic / CAH: 2 cards and a CTA bar | #f8f8f8 |
| 10 | Fits Your Practice: 6 icon cards | AzureMist |
| 11 | In-house vs MedCare MSO comparison and the pricing button | white |
| 12 | Results: 2 case cards | AzureMist |
| 13 | Switching: 4 numbered steps, illustration 412111 and the Plan My Switch button | LightGreenBackground |
| 14 | Serving Practices: 12 location chips and See All States (/states/) | DeepSkyBlue |
| 15-17 | Testimonials, FAQ (9), bottom CTA (Texas b7c86b8) with `nh-links` | white, white, #f8f8f8 |

## Notes
- No hero button: the audit form is the banner CTA, as on Oklahoma, Maine and Montana.
- Doc fixes:
  - "Hampahsire" corrected to "Hampshire".
  - The split "1" + "3 critical access hospitals" link was merged into one link.
  - The trailing period was dropped from the bottom button text.
- The doc has no EHR section, so none is included.
- No New Hampshire banner or thumbnail yet: the hero uses placeholder 376853 (`NH_HERO`).

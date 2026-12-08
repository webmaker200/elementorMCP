# Wisconsin state page

Live: https://medcaredemo.online/medcare/states/medical-billing-wisconsin/ (post 412415, public)

Built from the content doc "Medical Billing Services in Wisconsin". The copy is the doc's own text; nothing is invented.

## Rebuild / deploy
- `python3 tools/build_wi.py` writes `build/wi_data.json` from the cached California (386954) and Texas (386960) source data.
- `python3 tools/deploy_wi.py --public` (or `--password PW`) backs up the current version, writes the data and the Yoast title and description, then runs `new-york/tools/touch.py` to regenerate the CSS.

## Sections (background)
| # | Section | Source layout | Background |
|---|---------|---------------|------------|
| 1 | Hero: copy and audit form (white box) | California d8ac86e | banner image |
| 2 | KPIs | California ad92569 | white |
| 3 | Health Systems Own Health Plans: ownership table | new (navy header, alternating rows, green accent) | #f8f8f8 |
| 4 | ForwardHealth Billing: 3 cards | new pastel cards with icons | white |
| 5 | Claim Deadlines: 5 numbered cards | California 242f0fb | AzureMist |
| 6 | Deadlines CTA box | Texas 49834db | #f8f8f8 |
| 7 | Workers' Comp: copy and illustration (no button, as in the doc) | Texas d024879 | LightSkyBlue |
| 8 | Our Specialties | California ce0a3b8 | white |
| 9 | Telehealth and Surprise Billing: illustration and two H3s | Texas 0d893b1 | #f8f8f8 |
| 10 | EHR carousel | Texas 57e694b | DeepSkyBlue |
| 11 | Regions: 5 columns | new | AzureMist |
| 12-13 | Testimonials, FAQ (5) | California 5f5a6aed, d303d44 | white |
| 14 | Bottom CTA and hidden external-link script (`wi-links`) | Texas b7c86b8 | #f8f8f8 |

Every card has the hover effect: scale 1.02 with a soft blue shadow.

## Images still needed
No Wisconsin banner or thumbnail is in the Media Library yet. The hero uses placeholder 376853 (`WI_HERO`), and there is no featured image (`WI_THUMB = None`). Once they are uploaded, set both in `build_wi.py` and redeploy.

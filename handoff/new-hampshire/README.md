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
| 2-3 | One white card: the 4 stats on top and a green 1.5% a Month strip with the Check My Late Claim button below | AzureMist |
| 4 | Where NH Practices Lose Claim Revenue: 5 numbered cards (California 242f0fb) | white |
| 5 | End-to-End Services: 9 pastel cards | #f8f8f8 |
| 6 | Payers We Bill: 3 icon rows and the doctor image 412474 (supplied by the user) | AzureMist |
| 7 | Deadline table as 6 cards and a CTA card | DeepSkyBlue |
| 8 | NH Medicaid Care Management: 5-step timeline and the steps illustration 412459 on the right (hidden on phones) | white |
| 9 | Rural Health Clinic / CAH: 2 cards and a CTA bar | #f8f8f8 |
| 10 | Fits Your Practice: 6 icon cards | AzureMist |
| 11 | In-house vs MedCare MSO comparison and the pricing button | white |
| 12 | Results: 2 case cards | AzureMist |
| 13 | Switching: 4 numbered steps, illustration 412111 and the Plan My Switch button | LightGreenBackground |
| 14 | Serving Practices: California 245b176 photo-card city grid (6 per row), See All States (/states/) | blue photo background (template) |
| 15-17 | Testimonials, FAQ (9), bottom CTA (Texas b7c86b8, button "Get Free Revenue Audit") with `nh-links` | white, white, #f8f8f8 |

## Notes
- No hero button: the audit form is the banner CTA, as on Oklahoma, Maine and Montana.
- Doc fixes:
  - "Hampahsire" corrected to "Hampshire".
  - The split "1" + "3 critical access hospitals" link was merged into one link.
  - The trailing period was dropped from the bottom button text.
- The doc has no EHR section, so none is included.
- No New Hampshire banner or thumbnail yet: the hero uses placeholder 376853 (`NH_HERO`).
- **Steps illustration.** `assets/nh-medicaid-billing-steps.webp` (37 KB) is rendered by `tools/make_steps.py` and uploaded as media 412459, with alt text set.
- **City photos are placeholders.** They reuse existing Kentucky photos (as on Alaska) until New Hampshire city photos are uploaded. Set `CITY_IMG` in `build_nh.py` to the new ids.
- **Alt text lives in the Media Library.** Elementor takes image alt text from the Media Library, not from the page data. Library alt text was added to 412111, 412373, 387073, 390015, 386993 and 390009.

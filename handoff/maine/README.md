# Maine state page

Live: https://medcaredemo.online/medcare/states/medical-billing-maine/ (post 412424, public)

Built from the content doc "Medical Billing Services in Maine". The copy is the doc's own text.

## Rebuild / deploy
- `python3 tools/build_me.py` writes `build/me_data.json` from the cached California (386954) and Texas (386960) source data.
- `python3 tools/deploy_me.py --public` (or `--password PW`) backs up the current version, writes the data and the Yoast title and description, then runs `new-york/tools/touch.py`.

## Sections (background)
| # | Section | Layout | Background |
|---|---------|--------|------------|
| 1 | Hero: copy and audit form (white box) | California d8ac86e | banner image |
| 2 | Results Across MedCare MSO Clients: 4 KPI cards | new | white |
| 3 | Ready to Grow: rounded blue banner card with growth icon and Request a Demo button | new | AzureMist |
| 4 | MaineCare Has No MCOs: intro and claim-flow box, 3 cards, 4 numbered "hold up" steps | new | #f8f8f8 |
| 5 | 2026 Primary-First Rule: 3 pastel cards | new | white |
| 6 | Fix MaineCare Claims callback bar | Texas 48a690a | AzureMist |
| 7 | Services, Eligibility to Payment: 6 numbered steps | California cbfc466 | brand blue |
| 8 | Patient Billing: 3 icon cards and the Review My Self-Pay Process button | new | #f8f8f8 |
| 9 | Maine Payers We Bill: 2 cards and 1 full-width card | California d4a5b2b | AzureMist |
| 10 | Specialties We Bill in Maine | California ce0a3b8 | white |
| 11 | Talk to a Billing Specialist: banner card with phone icon, Call 800-640-6409 (tel link) | new, same card as #3 | #f8f8f8 |
| 12 | Practices Across Maine: copy and Google Maps embed (HTML widget iframe) | new | AzureMist |
| 13-14 | Testimonials, FAQ (7) | California 5f5a6aed, d303d44 | white |
| 15 | Bottom CTA and hidden external-link script (`me-links`) | Texas b7c86b8 | #f8f8f8 |

## Notes
- **No hero button.** The doc's "Get a Free Maine Claim Review" button isn't in the banner: the audit form is the banner CTA, as on Oklahoma.
- **Link fixes.**
  - The doc's Bureau of Insurance link carried `?utm_source=chatgpt.com`. It was removed.
  - The doc linked "Cover.ME.gov" to `cover.me.gov`. All CoverME.gov links point to https://www.coverme.gov/.
- **Map.** The Elementor Google Maps widget rendered nothing inside an atomic div, so the map is an HTML-widget iframe instead.
- **Images.** No Maine banner or thumbnail is in the Media Library yet. The hero uses placeholder 376853 (`ME_HERO`), and `ME_THUMB` is None.

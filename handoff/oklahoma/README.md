# Oklahoma state page (states post 412337)

Live: https://medcaredemo.online/medcare/states/medical-billing-oklahoma/
Content: Google Doc "Medical Billing Services in Oklahoma" (1C9f2Q74_KSkmP_22ia4timIrBGX2Md1H_pgLMShbmh0), built 2026-12-08.

## Build and deploy
- `python3 tools/build_ok.py` writes `build/ok_data.json`. Use `--fresh` to re-read the source pages; they are cached under `/tmp/claude-0/src_<id>.json`.
- `python3 tools/deploy_ok.py --public` (or `--password PW`) creates or updates the post, backs up the previous version, writes the data and Yoast meta, then runs `new-york/tools/touch.py` to regenerate the CSS.

## Sections and backgrounds
| # | Section | Source | Background |
|---|---|---|---|
| 1 | Hero: copy and audit form in a white box (no button, per client) | California d8ac86e | photo (placeholder) |
| 2 | KPIs (4) and the "Find Out What's Holding Up Your Claims" box (phone number as a tel: link) | Texas d2e03a9 | white |
| 3 | Outsourced services (8 icon boxes, 2 per row; hover via each container's custom CSS) | Texas 0497ce3 | light grey |
| 4 | Prompt pay, filing and refund rules (4 icon cards, 4 per row, same layout as Massachusetts "Payers We Bill"; `law_cards()`) and the "Book a Free Oklahoma Claims Review" box | Texas 1d90565 | white |
| 5 | Five SoonerCare / SoonerSelect steps | blue step band (`alaska/tools/build_ak.medicaid_section`) | DeepSkyBlue |
| 6 | Rural and tribal encounter billing (3 items and photo; links in HealthGreen) | Texas c8217cf | AzureMist |
| 7 | Specialties carousel (6 linked compact cards, 5 per view on desktop; V4 heading section and V3 nested carousel) | Alabama 1d236f4 and b7cc19d | white |
| 8 | Six-step process (numbered cards; Alabama's "Anesthesia" button removed) | Alabama 3779db1 | AzureMist |
| 9 | EHR carousel with intro | Texas 57e694b | DeepSkyBlue |
| 10 | Reasons to move (check list and photo 412384 `medcare-doctor-blue-curve-transparent.webp`) | Kansas e18fdb1 | light grey |
| 11 | Testimonials | California 5f5a6aed | white |
| 12 | FAQs (7) | California d303d44 | white |
| 13 | Bottom CTA bar (with the hidden `ok-links` script) | Texas b7c86b8 | light grey |

## Notes
- No new global classes; brand colour variables only; cards scale to 1.02 on hover.
- Links: medcaremso.com links open in the same window. External links get `rel="nofollow noopener"` and a new tab from the `ok-links` script. Buttons use `utm_source=medical-billing-oklahoma`.
- Specialty icons are existing Media Library SVGs: 4612, 172, 381769, 4614, 412072 and 4636. "Home Health and Hospice" links to both specialty pages.
- Images: no Oklahoma banner or thumbnail was in the Media Library at build time. The hero uses the generic doctor banner (376853) and the post has no featured image. Set `OK_HERO` / `OK_THUMB` in `tools/build_ok.py` (and the post's featured_media) once they are uploaded.

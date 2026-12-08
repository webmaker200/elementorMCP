# Missouri state page (states post 412393)

Live: https://medcaredemo.online/medcare/states/medical-billing-missouri/
Content: Google Doc "Medical Billing Services in Missouri" (1dnxPFAnKYJqy-SAJv-oqtcGN5y1CNp0pcjaRE7hXUPw), built 2026-12-08.

## Build and deploy
- `python3 tools/build_mo.py` writes `build/mo_data.json`.
- `python3 tools/deploy_mo.py --public` (or `--password PW`) creates or updates the post, backs up the previous version, writes the data and Yoast meta, then runs `new-york/tools/touch.py` to regenerate the CSS.

## Sections and backgrounds
| # | Section | Source | Background |
|---|---|---|---|
| 1 | Hero: copy and audit form in a white box (no button in the doc) | California d8ac86e | photo (placeholder) |
| 2 | KPIs (98.5% / 96% / 50+) | California ad92569 | white |
| 3 | Missouri's Claim Clocks table (6 rows) and note | new (`clocks_section`) | light grey |
| 4 | MO HealthNet two lanes (light-blue lane boxes), the "trap" box and a closing line | Texas b289cf6 (the "which plan" pill removed) | white |
| 5 | Two Blue Cross Plans (text and handshake illustration 390009) | Behavioral Health row classes | AzureMist |
| 6 | "Are Missouri deadlines costing your practice?" CTA box | Texas 49834db | light grey |
| 7 | Our Specialties | California ce0a3b8 | white |
| 8 | Other Missouri Payers and Rules: 2-column cards with icon, Payer/Rule tag and number; Medicare blue, Telehealth green; State Employee Plans full width with 2 text columns | new (`others_section`) | AzureMist |
| 9 | EHR carousel | Texas 57e694b | DeepSkyBlue |
| 10 | St. Louis / Kansas City: 2 cards with a pin icon, coloured top edge and a "Main commercial Blue plan" row (Anthem / Blue KC), and a dashed "Across the state" strip | new (`cities_section`) | light grey |
| 11 | Testimonials | California 5f5a6aed | white |
| 12 | FAQs (9; the "how do I choose" answer uses bullet lines) | California d303d44 | white |
| 13 | Bottom CTA bar (with the hidden `mo-links` script) | Texas b7c86b8 | light grey |

## Notes
- No new global classes; brand colour variables only; cards scale to 1.02 on hover.
- Links: medcaremso.com links open in the same window. External links (justia, revisor.mo.gov, emomed.com, mo.gov, bluekc.com) open in a new tab with nofollow. Buttons use `utm_source=medical-billing-missouri`.
- The lane badges "About 2 in 10 members" / "About 8 in 10 members" come from the doc's own figure ("about 8 out of 10 ... managed care").
- Images: no Missouri banner or thumbnail yet. The hero uses the generic doctor banner (376853) and the post has no featured image. Set `MO_HERO` / `MO_THUMB` in `tools/build_mo.py` once they are uploaded.
- Doc typos fixed: "Kanasas" / "Knasas" → "Kansas", "netowrk" → "network", "Kansas city" → "Kansas City", "works" → "work" (St. Louis practices), "Where our experts play their part?" → "Where do our experts play their part?", "keep the track" → "keep track", "HealthNet members" → "MO HealthNet members".

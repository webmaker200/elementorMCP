# North Dakota state page

Live: https://medcaredemo.online/medcare/states/medical-billing-north-dakota/ (post 412487, public)

Built from the content doc "Medical Billing Services in North Dakota". The copy is the doc's own text, and the screenshots set the layouts.

## Rebuild / deploy
- `python3 tools/build_nd.py` writes `build/nd_data.json`.
- `python3 tools/deploy_nd.py --public` (or `--password PW`) deploys.

## Sections (background)
| # | Section | Background |
|---|---------|------------|
| 1 | Hero: copy and audit form (California d8ac86e) | banner image |
| 2 | Who Pays for Medicaid Expansion Patients: 2 H3s and illustration 387073 | #f8f8f8 (light grey, changed from light green at the user's request) |
| 3 | Timely filing infographic, built from native elements (doc blocks 1-7) | white |
| 4 | Billing Sanford and BCBSND: copy and handshake illustration (Texas d024879) | AzureMist (same as the CTA below) |
| 5 | CTA box (Texas 49834db): Request a Free Billing Review | AzureMist |
| 6 | WSI Workers' Comp: copy, check list and umbrella illustration 390015 (Texas 0d893b1) | white |
| 7 | Our Specialties (unchanged) | #f8f8f8 |
| 8 | Rural and Tribal Billing: Rural Care full width on top (text in 2 columns), Tribal and Border Care side by side below | white |
| 9 | EHR carousel, 5 logos per view on desktop | DeepSkyBlue |
| 10-11 | Testimonials, FAQ (4) with `nd-links` | white |

The timely filing infographic (doc blocks 1-7) has these parts:
1. A 180-day ring (conic gradient) beside the eyebrow, H2, intro and the short-answer box.
2. A bar chart on a 0-365 scale. Each bar's width is its days / 365, and the crossover bar is striped for the 60-day wait.
3. A navy example strip.
4. Proof columns: accepted and not accepted.
5. The holding-trap warning box.
6. The override steps beside a grey reasons panel with chips.
7. The closing line and source.

The screenshot's "[Ops: confirm.]" was a draft note, so it was left out.

## Notes
- No hero button: the audit form is the banner CTA, as on the other state pages.
- The doc has no bottom CTA text, so the page ends with the FAQ.
- No North Dakota banner or thumbnail yet: the hero uses placeholder 376853 (`ND_HERO`).

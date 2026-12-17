# Utah state page

Post 412682 — https://medcaredemo.online/medcare/states/medical-billing-utah/

Build: `python3 tools/build_ut.py` then `python3 tools/deploy_ut.py --public` (or `--password PW`). Shares table/CTA helpers with ../wyoming/tools/build_wy.py.

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | Our Medical Billing Results (3 KPI cards) | PureWhite |
| 3 | Utah Medical Billing at a Glance (5-column payer table + sources) | AzureMist |
| 4 | Medicaid: ACO card, behavioral health by county (UMIC / PMHP), 365-day clock list, "Get Medical Billing Services in Utah" CTA | PureWhite |
| 6 | Billing Select Health and Regence: market-share bars, 5 prompt pay rule cards | AzureMist |
| 7 | Our Specialties ("This section will remain the same", California ce0a3b8) | BackGround |
| 8 | How Do You Bill PEHP: copy left, navy rules panel right | PureWhite |
| 9 | Workers' Comp (full-width copy + 4-step flow) | LightGreenBackground |
| 10 | EHR carousel (5 slides desktop) | DeepSkyBlue |
| 11 | What Changes in 2027 (3 cards; first on white) | AzureMist |
| 12 | Testimonials | PureWhite |
| 13 | FAQs (5) | PureWhite |

Notes
- Hero button "Get a Free Billing Review" omitted (hero buttons removed site-wide on Oklahoma).
- CTA button goes to request-demo?utm_source=medical-billing-utah. The doc has no links.
- All infographics are native (no new images). Hero background is the shared placeholder 376853.

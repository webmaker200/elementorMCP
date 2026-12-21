# Iowa state page

Post 412694 — https://medcaredemo.online/medcare/states/medical-billing-iowa/

Build: `python3 tools/build_ia.py` then `python3 tools/deploy_ia.py --public` (or `--password PW`). Shares table/CTA helpers with ../wyoming/tools/build_wy.py.

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | Our Medical Billing Results (3 KPI cards) | PureWhite |
| 3 | Iowa Medical Billing Myths vs Facts (5 myth / fact rows) | AzureMist |
| 4 | Does Iowa Medicaid Have One Set of Billing Rules? (copy + MCO / FFS split diagram, filing-limits table, "Not Sure Which Iowa Filing Limit Applies?" CTA) | PureWhite |
| 5 | Iowa Workers' Comp Billing Without a Fee Schedule (5 rule cards) | LightGreenBackground |
| 6 | Why Wellmark Policies Shape Iowa Commercial Billing (85% / 89% rings) | AzureMist |
| 7 | Our Specialties ("This section will remain the same", California ce0a3b8) | BackGround |
| 8 | Verify Iowa Medicaid Eligibility at Every Visit (3 cards + closing line) | PureWhite |
| 9 | EHR carousel (5 slides desktop) | DeepSkyBlue |
| 10 | How MedCare MSO Handles Iowa Medical Billing (7 items) | LightGreenBackground |
| 11 | Testimonials | PureWhite |
| 12 | FAQs (6) | PureWhite |

Notes
- The doc has no hero button and no links. The CTA button goes to request-demo?utm_source=medical-billing-iowa.
- Intros run full width; the CTA sits inside its section (per Utah / Wyoming feedback).
- All infographics are native (no new images). Hero background is the shared placeholder 376853.

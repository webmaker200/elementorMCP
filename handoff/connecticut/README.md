# Connecticut state page

Post 412773 — https://medcaredemo.online/medcare/states/medical-billing-connecticut/

Build: `python3 tools/build_ct.py` then `python3 tools/deploy_ct.py --public` (or `--password PW`). Shares helpers with ../wyoming and ../iowa tools.

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | The Numbers Behind Our Medical Billing Services in Connecticut (3 KPI cards) | PureWhite |
| 3 | One Claims System, Five Places to Send Prior Authorizations (copy, 5 authorization routes, example, 4 steps, "Not Sure Where a Prior Authorization Goes?" CTA) | AzureMist |
| 4 | Connecticut's 2027 Coverage Changes for Adults Without Children (copy + key-figure panel) | PureWhite |
| 5 | How We Handle Connecticut Billing Laws for Your Practice (8 numbered cards, California laws style) | BackGround |
| 6 | Medical Billing Experts for Connecticut Practices (3 specialist cards on light blue / yellow / green tints) | PureWhite |
| 7 | Medical Billing and Coding Services in Connecticut (7 cards + "See What Full-Service Billing Would Cost" quote card) | AzureMist |
| 8 | Connecticut Denials We Prevent (table) | LightGreenBackground |
| 9 | Specialties We Bill in Connecticut (California ce0a3b8 + doc intro) | PureWhite |
| 10 | All Nine Planning Regions (California city-grid band 245b176, region cards with pins; no photos) | photo overlay (blue) |
| 11 | In-House vs Outsourcing (comparison table) | PureWhite |
| 12 | How Your Connecticut Billing Moves to MedCare MSO (illustration 412752 + 3 steps) | AzureMist |
| 13 | Testimonials | PureWhite |
| 14 | Frequently Asked Questions (7) | PureWhite |
| 15 | Hand Off Authorizations and Claim Follow-Up (bottom CTA band, California df3702f) | BackGround |

Notes
- Hero button "Book a Free Consultation" omitted (hero buttons removed site-wide on Oklahoma). The doc has no EHR section.
- All CTA buttons go to request-demo?utm_source=medical-billing-connecticut.
- External links (ctdssmap.com, portal.ct.gov, cga.ct.gov) get nofollow + new tab from the hidden ct-links HTML widget.
- Hero background is the shared placeholder 376853.

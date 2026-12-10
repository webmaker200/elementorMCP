# Idaho state page

Post 412541 — https://medcaredemo.online/medcare/states/medical-billing-idaho/

Build: `python3 tools/build_id.py` then `python3 tools/deploy_id.py --public` (or `--password PW`).

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | Numbers That Define Our Medical Billing Services in Idaho (native KPI cards: icon tile, number, label, coloured left border) | PureWhite |
| 3 | Gainwell Enrollment: steps, start-date timeline, behavioral health panel (native) | BackGround |
| 4 | Two Blues and an Intermountain Plan (New Hampshire services-card style) | PureWhite |
| 5 | 30/45-Day Prompt Pay: clock table, example timeline, denial steps, late pay, exclusions (native) | AzureMist |
| 6 | 365 Days to File + CTA in one section: stat tiles, crossover card, Medicare card, CTA card | PureWhite |
| 7 | Workers' Comp Pays the Lowest of Three Numbers (infographic 412556, tools/make_wc.py) | BackGround |
| 8 | Our Specialties | PureWhite |
| 9 | Medical Billing Services from Lewiston to Pocatello (map 412557, tools/make_regions.py) | LightGreenBackground |
| 10 | EHR carousel (5 slides desktop) | DeepSkyBlue |
| 11 | Testimonials | PureWhite |
| 12 | FAQs (5) | PureWhite |

Notes
- Hero button "Talk to an Idaho Billing Specialist" omitted (hero buttons removed site-wide on Oklahoma).
- Doc image10 (AI-detector screenshot) is not page content.
- Hero background is the shared placeholder 376853; no featured image yet.
- Gainwell, Who Pays, Prompt Pay and 365 Days sections use full content width (no max-width cap).

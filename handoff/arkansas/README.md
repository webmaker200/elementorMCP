# Arkansas state page

Post 412738 — https://medcaredemo.online/medcare/states/medical-billing-arkansas/

Build: `python3 tools/build_ar.py` then `python3 tools/deploy_ar.py --public` (or `--password PW`). Shares helpers with ../wyoming/tools/build_wy.py and ../iowa/tools/build_ia.py.

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | Who Pays This Arkansas Claim? (routing table + closing line) | PureWhite |
| 3 | Billing Traditional Arkansas Medicaid (copy left, infographic 412743 right) | AzureMist |
| 4 | How Are ARHOME Claims Billed? (why it matters, two carriers, two routes, takeaway + sources) | PureWhite |
| 5 | PASSE Billing (four PASSEs, 3 entry steps, rules table, takeaway + sources) | LightGreenBackground |
| 6 | Timely Filing: The 12-Month Rule (infographic 412742 left; copy + "Don't Let Arkansas Claims Age Out" CTA right) | AzureMist |
| 7 | Why Arkansas Blue Cross Shapes Commercial Billing (69% / 71% rings) | PureWhite |
| 8 | Our Specialties ("This section remains the same", California ce0a3b8) | BackGround |
| 9 | Arkansas Workers' Comp Fee Schedule Rules (full-width copy, lowest-of-three panel, 3 info cards) | LightGreenBackground |
| 10 | EHR Flexible Solutions in Arkansas (5 slides desktop) | DeepSkyBlue |
| 11 | How MedCare Handles Arkansas Medical Billing (Kansas "Why ... Choose MedCare MSO" layout e18fdb1: check list + photo) | site grey band |
| 12 | Testimonials | PureWhite |
| 13 | FAQs (5) | PureWhite |
| 14 | Talk to an Arkansas Billing Specialist: standard bottom CTA band (California df3702f) | BackGround |

Notes
- The doc has no hero button and no links. CTA buttons go to request-demo?utm_source=medical-billing-arkansas.
- Intros run full width; the timely-filing CTA sits inside its section.
- Infographics: tools/make_infographics.py -> tools/render_webp.js (WebP < 100 KB, encoded in Chromium) -> tools/upload_assets.py (alt text from assets/alts.json; ids in media.json).
- Other visuals are native. Hero background is the shared placeholder 376853.

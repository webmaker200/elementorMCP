# Wyoming state page

Post 412676 — https://medcaredemo.online/medcare/states/medical-billing-wyoming/

Build: `python3 tools/build_wy.py` then `python3 tools/deploy_wy.py --public` (or `--password PW`).

| # | Section | Background |
|---|---------|------------|
| 1 | Hero + audit form (California d8ac86e) | photo overlay |
| 2 | Outsource ... Without Juggling Payer Portals: portal table, specialists card, "Ready to Stop Juggling Payer Portals?" CTA | BackGround |
| 3 | Medicaid revalidation by June 2028: risk table, NPI card, "Not Sure When Revalidation Is Due?" CTA | PureWhite |
| 4 | First 60 days: 4-step timeline | AzureMist |
| 5 | Workers' comp 30-day clock: deadlines, bill-due calendar, CorVel card | PureWhite |
| 6 | Gold cards: decision-clock tiles, how to earn, BCBSWY Availity, "Review My Auth Approvals" CTA | LightGreenBackground |
| 7 | Monthly report table + KPIs (98.5%, 35%, 96%) | PureWhite |
| 8 | The Wyoming Payers We Bill (4 cards) + "Review My Payer Mix" CTA | BackGround |
| 9 | Billing and coding services (7 cards + quote CTA card) | AzureMist |
| 10 | Rural clinics and small practices (5 cards + "Ask us") | PureWhite |
| 11 | All counties (23 chips) | LightGreenBackground |
| 12 | EHR carousel (5 slides desktop) | DeepSkyBlue |
| 13 | Testimonials | PureWhite |
| 14 | FAQs (7) | PureWhite |
| 15 | Closing CTA "Work With a Medical Billing Company in Wyoming..." | AzureMist |

Notes
- Hero button "Request a Wyoming Billing Review" omitted (hero buttons removed site-wide on Oklahoma).
- All doc CTA buttons go to request-demo?utm_source=medical-billing-wyoming.
- External links (health.wyo.gov, wyoleg.gov) get nofollow + new tab from the hidden wy-links HTML widget.
- All infographics are native (no new images). Hero background is the shared placeholder 376853.

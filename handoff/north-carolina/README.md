# North Carolina state page (layout rebuild)

Post 399918 — https://medcaredemo.online/medcare/states/medical-billing-north-carolina/
Content source of truth: https://medcaremso.com/states/medical-billing-north-carolina/

Build: `python3 tools/build_nc.py` then `python3 tools/deploy_nc.py` (backs up to backup/, writes only `_elementor_data`; title, slug, SEO meta, featured image and status are untouched).

| # | Section | Background |
|---|---------|------------|
| 1 | Hero: California d8ac86e layout with NC copy (H1 + 5 checks) and NC form card copy; form button "Submit Now" | photo overlay |
| 2 | What Makes Us the Top Medical Billing Company in North Carolina? (6 KPI cards + "Ready to Grow Revenue" CTA, Request a Demo) | PureWhite |
| 3 | Why North Carolina Providers Must Outsource Their Billing? (copy + Key Problems cards, illustration 399943) | AzureMist |
| 4 | How MedCare MSO Actually Helps North Carolina Providers? (illustration 399944, copy + 4 solution checks) | PureWhite |
| 5 | Our Specialties (California ce0a3b8; same 10 specialties and links as live) | BackGround |
| 6 | Why North Carolina Providers Choose Us? (copy + 4 feature cards, icons 399945-399948) | LightGreenBackground |
| 7 | EHR-Compatible Billing Solutions for North Carolina Providers (Texas 57e694b) | DeepSkyBlue |
| 8 | We Cover Every Specialty with 1200+ Certified Experts (copy, photo 387142) | AzureMist |
| 9 | Testimonials | PureWhite |
| 10 | Frequently Asked Questions (5) | PureWhite |
| 11 | Bottom CTA band (California df3702f): "Stop Losing North Carolina Revenue ..." + Schedule a Free Demo -> /contact/ | BackGround |

Content synced from live (the demo had drifted)
- Why Choose Us paragraph: added "As part of our healthcare revenue cycle management services" with its link.
- 1200+ experts paragraph: live wording, "MedCare MSO" linked to the home page.
- FAQ "practices of all sizes": live answer.
- Bottom CTA: live heading (demo said "Stop Losing Your Dental Revenue...") and live button "Schedule a Free Demo" -> /contact/.
- KPI values as on live: 7-14, 35%, Up to 35%, 96%, 98.5%, 50+.
- Hero form button "Submit Now" (live); form email subject now says North Carolina (the old one said California).

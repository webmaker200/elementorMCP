# North Carolina state page (layout rebuild)

Post 399918 — https://medcaredemo.online/medcare/states/medical-billing-north-carolina/
Content source of truth: https://medcaremso.com/states/medical-billing-north-carolina/

Build: `python3 tools/build_nc.py` then `python3 tools/deploy_nc.py` (backs up to backup/, writes `_elementor_data` and the Yoast title/description from the changes doc; title, slug, featured image and status are untouched).
Changes doc: "Medical Billing Services in North Carolina - Changes" (Google Doc 1dlmsb0w...).

| # | Section | Background |
|---|---------|------------|
| 1 | Hero: California d8ac86e layout with NC copy (H1 + 5 points with plain green checks) and NC form card copy; form button "Submit Now" | photo overlay |
| 2 | What Makes Us the Top Medical Billing Company in North Carolina? (6 KPI cards + "Ready to Grow Revenue" CTA, Request a Demo) | PureWhite |
| 3 | Why North Carolina Providers Must Outsource Their Billing? (copy + Key Problems cards, illustration 399943) | AzureMist |
| 4 | How MedCare MSO Actually Helps North Carolina Providers? (illustration 399944, copy + 4 solution checks) | PureWhite |
| 5 | How Our Medical Billing Services in North Carolina Handle Every Payer (sticky heading card left, 6 payers as a numbered route list right) | BackGround |
| 6 | North Carolina Payment Rules We Hold Payers To (two balanced columns of rule cards with key-figure headers) + "Find Out What North Carolina Payers Still Owe You" CTA | PureWhite |
| 7 | What's Changing for North Carolina Practices From 2026 to 2028 (live Alabama "How it works" layout, 4 numbered cards) | AzureMist |
| 8 | Our Specialties (California ce0a3b8; same 10 specialties and links as live) | PureWhite |
| 9 | Why North Carolina Providers Choose Us? (copy + 4 feature cards, icons 399945-399948) | LightGreenBackground |
| 10 | EHR-Compatible Billing Solutions for North Carolina Providers (Texas 57e694b) | DeepSkyBlue |
| 11 | We Cover Every Specialty with 1200+ Certified Experts (copy, photo 412388 bottom-aligned, no bottom padding) | PureWhite |
| 12 | A Medical Billing Company in North Carolina From the Mountains to the Coast (California city grid 245b176; 8 region cards with pin + cities, no photos yet) | photo overlay (blue) |
| 13 | Switching to Our Medical Billing Services North Carolina Practices Trust (live Maryland layout, illustration 412752, 3 steps) | AzureMist |
| 14 | Testimonials | PureWhite |
| 15 | Frequently Asked Questions (5 live + 3 from the changes doc) | PureWhite |
| 16 | Bottom CTA band (California df3702f): "Stop Losing North Carolina Revenue ..." + Schedule a Free Demo -> /contact/ | BackGround |

Content synced from live (the demo had drifted)
- Why Choose Us paragraph: added "As part of our healthcare revenue cycle management services" with its link.
- 1200+ experts paragraph: live wording, "MedCare MSO" linked to the home page.
- FAQ "practices of all sizes": live answer.
- Bottom CTA: live heading (demo said "Stop Losing Your Dental Revenue...") and live button "Schedule a Free Demo" -> /contact/.
- KPI values as on live: 7-14, 35%, Up to 35%, 96%, 98.5%, 50+.
- Hero form button "Submit Now" (live); form email subject now says North Carolina (the old one said California).

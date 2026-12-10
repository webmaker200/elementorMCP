# South Dakota state page

Live: https://medcaredemo.online/medcare/states/medical-billing-south-dakota/ (post 412481, public)

Built from the content doc "Medical Billing Services in South Dakota". The copy is the doc's own text, and the screenshots set the layouts.

## Rebuild / deploy
- `python3 tools/build_sd.py` writes `build/sd_data.json`. It reuses the Maine and New Hampshire helpers.
- `python3 tools/deploy_sd.py --public` (or `--password PW`) deploys.
- `tools/make_hub.py` renders the six-step hub diagram, which is uploaded as media 412480 (44 KB WebP, alt text set).

## Sections (background)
| # | Section | Background |
|---|---------|------------|
| 1 | Hero: copy and audit form (California d8ac86e) | banner image |
| 2 | What Makes Us the Leading…: 4 icon badges | white |
| 3 | Medicaid Pays Only When the Referral Is Right: 4 icon cards | #f8f8f8 |
| 4 | When a Medicaid Rule Holds Up Payment: rows with when / what we do / the clock, closing with a white CTA bar (Referral Denials…, Get a Denial Review) | DeepSkyBlue |
| 6 | Six-Month Filing Deadline: 3 pastel cards | white |
| 7 | 2027 Expansion Changes: 3 stat chips and 2 cards | AzureMist |
| 8 | Insurance Laws: 4 numbered cards (California 242f0fb), closing with a dashed light-blue CTA bar (Did a Carrier Take Back…, Check My Takebacks) | white |
| 10 | Billing and Coding Services: 8 numbered cards and the Get a Custom Quote bar | AzureMist |
| 11 | How Our Services Work: 6 steps and the hub diagram (hidden on phones) | white |
| 12 | Payers We Bill: 3 icon rows, doctor image 412384 and the closing line | #f8f8f8 |
| 13 | Why Choose MedCare MSO: 5 cards and the Get a Free South Dakota Claim Review button | AzureMist |
| 14 | Specialties We Support (California ce0a3b8) with the doc intro and "Ask Us" line | #f8f8f8 |
| 15-17 | Testimonials, FAQ (6), bottom CTA (Texas b7c86b8): Schedule a Consultation, `sd-links` | white, white, #f8f8f8 |

## Notes
- No hero buttons: the audit form is the banner CTA, as on the other state pages.
- "SD Medicare Portal" in the referral section was corrected to "SD Medicaid Portal", matching the rest of the doc.
- The three 2027 stat chips (1 month, Every 6 months, 80 hours) use figures from the doc's own text, following the screenshot layout.
- No South Dakota banner or thumbnail yet: the hero uses placeholder 376853 (`SD_HERO`).

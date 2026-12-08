# Mississippi state page (states post 412303)

Live: https://medcaredemo.online/medcare/states/medical-billing-mississippi/
Content: Google Doc "Medical Billing Services in Mississippi" (1d0FQlNffe9JOVKbUd6RWIdavcmjvA3ABqfdAknSDNqo), built 2026-12-08.

## Build and deploy
- `python3 tools/build_ms.py` writes `build/ms_data.json`.
- `python3 tools/deploy_ms.py --public` (or `--password PW`) creates or updates the post, backs up the previous version, writes the data and Yoast meta, then runs `new-york/tools/touch.py` to regenerate the CSS.

## Sections and backgrounds
| # | Section | Source | Background |
|---|---|---|---|
| 1 | Hero: copy, "Talk to a Mississippi Billing Specialist" button, audit form in a white box | California d8ac86e and Texas button 2298cbb | photo (placeholder) |
| 2 | One Credentialing Door: intro, flow diagram (providers → DOM → 3 plans), Recredentialing and Revalidation cards | new | white |
| 3 | MississippiCAN after July 2025: before/now plan table and explanation | new | AzureMist |
| 4 | Claim deadlines (3 pastel cards) | Texas f73fb14 | white |
| 5 | "Keep Mississippi Claims on the 25-Day Track" CTA box | Texas 49834db | light grey |
| 6 | Blue Cross & Blue Shield of Mississippi and the State Plan | Texas d024879 | white |
| 7 | Our Specialties | California ce0a3b8 | light grey |
| 8 | Telehealth (illustrated row) | Behavioral Health classes bh-s69/22–26, image 380216 | white |
| 9 | EHR carousel | Texas 57e694b | DeepSkyBlue |
| 10 | Workers' Compensation (illustration and copy) | Texas 0d893b1 | white |
| 11 | Regions (4 numbered white cards) | California 242f0fb | AzureMist |
| 12 | Testimonials | California 5f5a6aed | white |
| 13 | FAQs (5) | California d303d44 | white |

The doc ends with the FAQ, so there is no closing CTA bar. The hidden `ms-links` script widget (nofollow and a new tab for external links) sits in the FAQ section.

## Notes
- No new global classes; brand colour variables only; cards scale to 1.02 on hover.
- Images: the Media Library has no Mississippi banner or state-card image yet.
  - The hero uses California's generic doctor banner (376853).
  - The post has no featured image.
  - When images are uploaded, set `MS_HERO` / `MS_THUMB` in `tools/build_ms.py` and redeploy.
- "5 Years" on the Revalidation card comes from the doc's design screenshot (42 CFR 455.414 revalidation cycle).
- Doc typos fixed: "Recredentaling" → "Recredentialing", "BSBSMS" → "BCBSMS", "requires" → "require" (telehealth law), "helps" → "help" (FAQ 1), "How much medical billing services cost" → "How much do medical billing services cost".

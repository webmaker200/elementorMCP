# Massachusetts state page (states post 412189)

Live: https://medcaredemo.online/medcare/states/medical-billing-massachusetts/
Content: Google Doc "Medical Billing Services in Massachusetts" (1yP6-qGr8SWtfMz9flhwIu-HKrm_ZVKyJr-epW0DTpQ4), built 2026-12-07.

## Build and deploy
- `python3 tools/build_ma.py` writes `build/ma_data.json`.
- `python3 tools/deploy_ma.py --public` does three things:
  1. It backs up the current page to `backup/`.
  2. It writes the data and the doc's Yoast title and description.
  3. It re-saves the page through Elementor. This runs `new-york/tools/touch.py` and regenerates the CSS.
- Use `--password PW` instead of `--public` to keep the page private for review. The post id is in `POST_ID.txt`.

## Sections, in the doc's order
1. Hero and form: California d8ac86e. The hero photo is California's generic doctor image, because the Media Library has no Massachusetts image.
2. KPIs: California ad92569, without the green box.
3. **New:** MassHealth decision tree: who gets the claim, with BILL/BH tags and the "Plans change" note.
4. **New:** MassHealth claim timeline: navy background, 5 checkpoints on a gradient line, and an audit button. On tablet and mobile the line runs vertically.
5. CTA "Are MassHealth deadlines costing your practice?": the Texas CTA box 49834db. On mobile it is full width with no arcs.
6. "Services We Provide": the Texas pastel cards f73fb14. Each card holds a checklist.
7. **New:** credentialing staircase (6 steps) and a note box with an "Explore Medical Credentialing" button. On tablet it shows 3 per row, then 2, then 1.
8. "Payers We Bill": the Texas compliance cards 1d90565 (4 cards).
9. Telehealth and "Patients With Both" rows: rebuilt from the Behavioral Health page's existing global classes. These are bh-s69/70, bh-s22–26, w-50 and p-0, with images 380216 and 380042.
10. **New:** "for Every Practice" cards (4) and a green "Where We Work" band.
11. Specialties (California ce0a3b8), EHR carousel (Texas 57e694b), testimonials shortcode (California 5f5a6aed), FAQ (California d303d44, grown from 6 to 8 items), bottom CTA (Texas b7c86b8).

## Notes
- No new global classes: sections use parent-container, H2s use specialties-heading, body copy uses global-text; everything else is local.
- Hover effect on cards: scale 1.02 with a soft blue shadow.
- External links (mass.gov, law.cornell.edu, malegislature.gov) open in a new tab. The V4 paragraph output drops `rel`, so a hidden V3 HTML widget (`ma-links`) in the bottom CTA adds `rel="nofollow noopener"` to external links in the page body. Same-site links open in the same window.
- The bottom CTA button had another page's utm tag; it is now set to `utm_source=medical-billing-massachusetts`.
- The post has no featured image (state card), because the Media Library has none for Massachusetts.

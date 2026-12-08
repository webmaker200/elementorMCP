# Alaska state page (states post 412265)

Live: https://medcaredemo.online/medcare/states/medical-billing-alaska/
Content: Google Doc "Medical Billing Services in Alaska" (1QecYik4skYGQtcfVoUSHHthjbzPK1oWXornTXh3EqJw), built 2026-12-07.

The client asked for a standard layout rather than a copy of every screenshot. The page mixes reused site sections with new V4 sections, and no layout appears twice in a row.

## Build and deploy
- `python3 tools/build_ak.py` writes `build/ak_data.json`.
- `python3 tools/deploy_ak.py --public` backs up the page, writes the data and the Yoast title and description, then re-saves through Elementor (`new-york/tools/touch.py`) so the CSS regenerates.
  - The first run creates the post with the thumbnail as its featured image.
  - Use `--password PW` to keep it private while reviewing.
  - The re-save step sometimes fails on a temporary connection error. If so, run `python3 ../new-york/tools/touch.py 412265` again.

## Sections and backgrounds
| # | Section | Source | Background |
|---|---|---|---|
| 1 | Hero: copy on the left, audit form on the right in a solid white box (same as Massachusetts and New York) | California d8ac86e; banner 412204 | photo |
| 2 | The Numbers Behind Cleaner Alaska Claims (4 KPIs and intro) | California ad92569 | light grey (same as 3) |
| 3 | Outsourced services (8 icon cards, 4 per row) | new | light grey |
| 4 | Billing laws (6 cards) and "Get a Free Alaska Claims Review" box | Texas 1d90565 | white |
| 5 | Alaska Medicaid without managed care (5 steps) | new | DeepSkyBlue |
| 6 | Where revenue slips, by payer (6 numbered white cards, 3 per row) | new (the old six-step card layout) | AzureMist |
| 7 | Tribal health and rural billing (intro, 2 stats, 3 cards) | new | LightGreenBackground |
| 8 | Six-step takeover: numbered timeline and hub diagram 412292 (`tools/make_hub.py`); step 6 icon 412293 | Kansas 1958f95 | light grey |
| 9 | Cities and regions: 17 photo cards (placeholder photos, Kentucky/South Carolina + Anchorage thumbnail) | California/Kentucky 245b176 | blue photo |
| 10 | EHR carousel with intro | Texas 57e694b | AzureMist |
| 11 | Why Alaska practices choose us (checklist left, photo right) | Kansas e18fdb1 | light grey |
| 12 | Testimonials shortcode | California 5f5a6aed | white |
| 13 | FAQ (8 questions) | California d303d44 | white |
| 14 | Bottom CTA bar | Texas b7c86b8 | light grey |

## Notes
- No new global classes: sections use parent-container, H2s use specialties-heading, body copy uses global-text; everything else is local.
- Brand colour variables only.
- Hover effect on cards: scale 1.02 with a soft blue shadow.
- Links:
  - medcaremso.com links open in the same window.
  - External links (akleg.gov, cms.gov, ruralhealthinfo.org) open in a new tab with `rel="nofollow noopener"`, added by the hidden `ak-links` script widget in the bottom CTA.
  - Buttons use `utm_source=medical-billing-alaska`.
- Images:
  - Banner: 412204 `alaska-cityscape-banner.webp`.
  - Thumbnail and featured image: 412203.
  - Alt text set on both.
- Doc typos corrected:
  - "free-for-service" → "fee-for-service"
  - "80th Percentile Appeal" → "Repeal"
  - "8371" → "837I"
  - "Kotezbue" → "Kotzebue"
  - A double space in "Denial Management  and Appeals"
- Leaving out "Our Specialties" is deliberate: the doc does not include that section.

- City photos are placeholders: swap them in the Elementor editor (or change `CITY_IMG` in `tools/build_ak.py`) once Alaska photos are uploaded.

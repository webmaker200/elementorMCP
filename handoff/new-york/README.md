# New York state page (states post 386956)

Live: https://medcaredemo.online/medcare/states/medical-billing-new-york/
Content: Google Doc "Medical Billing Services in New York (NY)" (rebuilt 2026-12-07).

## Backup of the old page
- `backup/new-york_386956_2026-12-07.json`: the old `_elementor_data`.
- `backup/new-york_386956_full-post_2026-12-07.json`: the full post record, including meta and Yoast.
- `backup/ny_386956_20261207-144701.json`: a snapshot taken by `deploy_ny.py` just before the write.
- WordPress draft copy of the old page: states post **412175** (`medical-billing-new-york-backup-2026-12-07`, noindex).
  To restore it, write its `_elementor_data` back to 386956, or copy the content in Elementor.

## Build
`python3 tools/build_ny.py` writes `build/ny_data.json`.

- Copied sections:
  - California 386954: hero with form, KPIs (the green box removed), payer cards (4 to 6) with the CTA box, specialties, EHR carousel, testimonials shortcode, FAQ (6 questions), bottom CTA.
  - Small-practices page 389513: the accordion, used for "Our Medical Billing Services in NY" (8 items).
  - Texas 386960: the pastel cards, used for "New York Payers We Bill for You" (intro removed; the doc has none).
- New V4 sections, built from the doc's designs:
  - region table
  - cities timeline (vertical on tablet and mobile)
  - "Practices Can Measure", with the sample report card
  - in-house vs outsourcing comparison
- Classes: no new global classes.
  - Sections use parent-container, H2s use specialties-heading, body copy uses global-text.
  - Everything else is local per-widget CSS.
- Hover effect on cards: scale 1.02 with a soft blue shadow over 0.3s.
- Links: same-site links open in the same window. CTA buttons reuse the California button, so they carry `data-class="custom-button"`.

## Deploy
`python3 tools/deploy_ny.py` does the following:

1. Backs up the current page.
2. Writes the data and the Yoast title/description through REST.
3. Runs `tools/touch.py`, which re-saves the page through the Elementor MCP and publishes it so the CSS regenerates.

To preview first:

1. Create a password-protected copy.
2. Run `tools/push_preview.py <id>`, then `tools/touch.py <id>`.
3. Screenshot it with `PW=... node tools/shot.js <url> <out> <width> <segment>`.

## Known
At 390px the page scrolls 5px sideways. The existing owl logo carousel causes this. The live California page has the same 5px overflow.

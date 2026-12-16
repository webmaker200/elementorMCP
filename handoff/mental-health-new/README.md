# Mental Health New page

Page 412651 — https://medcaredemo.online/medcare/mental-health-new/ (WordPress page, Elementor Header & Footer template)

Built from the design export "Mental Health Billing Page" (header, footer and the orange "Schedule a free Demo" band left out).

Rebuild: `python3 tools/build_mhn.py` then `python3 tools/deploy_mhn.py --public` (or `--password PW`).

Assets: `tools/prepare_assets.py <unpacked export>` writes WebP images and icons to `assets/`; `tools/upload_assets.py`
uploads them with alt text and records ids in `media.json`. The site refuses SVG uploads, so icons are 96px transparent WebP
(`tools/rasterize_icons.js`).

| # | Section | Background |
|---|---------|------------|
| 1 | Hero (copy, CTA + phone, photo with 3 floating badges) + trust bar (4 stats, 3 badges) | light green/blue gradient |
| 2 | Billing Problems That Cost Therapy Practices Every Month (6 cards + CTA bar) | PureWhite |
| 3 | Mental Health Billing Services for Every Type of Therapy Practice (6 cards + 2 link cards) | BackGround |
| 4 | Complete Mental Health Billing, From Intake to Payment (sticky intro + 8 service cards) | PureWhite |
| 5 | How Billing for Mental Health Services Works (your part card + 6-step panel) | AzureMist |
| 6 | Mental Health CPT Codes We Bill Every Day (code table + 3 side cards) | PureWhite |
| 7 | Insurance Payers We Bill (9 logos, grayscale to colour on hover, + 2 routing cards) | BackGround |
| 8 | Mental Health Billing Compliance (4 cards + 42 CFR Part 2 note) | PureWhite |
| 9 | Switching Your Billing Is Easier Than You Think (4 week cards with progress bars) | blue/green gradient |
| 10 | Works With the EHR You Already Use (6 logos) | BackGround |
| 11 | Simple Pricing (pricing card + 3 features) | PureWhite |
| 12 | In-House Billing vs. MedCare MSO (comparison table) | BackGround |
| 13 | Case study (3 info cards + before/after bars + quote) | blue/green gradient |
| 14 | What Mental Health Providers Say About Us (3 cards) | PureWhite |
| 15 | Mental Health Billing FAQs (nested-accordion, 10 items) | BackGround |
| 16 | Get a Free Mental Health Billing Audit (Elementor Pro form) | PureWhite |

Notes
- All links are `#` for now (buttons, inline links and phone numbers).
- Hover: cards scale 1.02 with a soft blue shadow; buttons lift and the arrow slides; logos go from grayscale to colour;
  table rows tint; hero badges float gently.
- The form reuses the California lead form's recipients and thank-you redirect, with this design's fields.
- Two duplicate uploads from failed attempts are unused: media 412614 (mh-ehr-healus) and 412604 (mh-ehr-therapynotes).

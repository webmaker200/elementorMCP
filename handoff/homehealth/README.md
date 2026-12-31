# Home Health Billing Services

Live: https://medcaredemo.online/medcare/specialties/home-health-billing-services/ (specialties post 375421). Built from the HTML design as native Elementor V4 widgets, with the rules agreed on the ophthalmology and neurosurgery pages applied from the start.

- `backup/` the page as it was: structure, content, rendered HTML, two screenshots. **Restore point: revision 413217** (tested, all 11 sections come back identical): `cd tools && python3 tryrestore.py 413217` puts it back as a draft copy, then publish.
- `media.json`, `assets/` ten photos and four product icons in the Media Library, all with alt text; the dashboard picture is the one uploaded for neurosurgery.
- `build/payload.json` what was sent, `build/map_live.json` element ids.
- `tools/build.py <tree.json> live publish` builds the page with `../ophthalmology/tools/convert.py`. Request the page twice after publishing so its styles are generated.

Notes
- Content width, tinted panels included, follows the site template (`parent-container`), not the design's 1240px.
- Demo buttons go to `https://medcaremso.com/request-demo/?utm_source=home-health-billing-services`.
- `parent-container` sets a 20px gap up to 880px, so photo and text almost touched on tablets; the page CSS sets 40px there.
- An image's alt text comes from the Media Library, not from the widget. The product icons are separate uploads because the ophthalmology ones have none.
- Phone values (up to 767px) are in `tools/phone_spacing.py`: 56px between sections, h1 30 / h2 26 / h3 17-22px, text and lists 15px, FAQ questions 16px, centred headings, buttons, figures and icon cards; checklists, tables, steps, denial lists and form fields stay left.
- Stacked layout: section photos go above their text, never two photos back to back.
- Audit form: saved in Elementor submissions and emailed to the same people as on the other two pages. It has not been test-submitted.
* FAQ: only the five questions of https://medcaremso.com/specialties/home-health-billing-services/ (`faqs.json`), at the user's request; the design file had ten. Revision 413230 is the page just before that. Tool: `ophthalmology/tools/faq.py`.
* FAQ answers fill the card up to the + icon at every width (the design stops them at 980px), at the user's request.

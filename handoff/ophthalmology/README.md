# Ophthalmology billing services redesign

Live: https://medcaredemo.online/medcare/specialties/ophthalmology-billing-services/ (specialties post 375429)

## Old page: how to get it back
* **WordPress restore point 413057** is the complete old page. It was test-restored on 2026-12-31: all 138 elements came back identical.
  `cd tools && python3 tryrestore.py 375429 413057` puts it in the draft copy; then publish it
  (`mcp.call('elementor-publish-document', {'post_id': 375429})`).
* `backup/` has the old page's structure, content, rendered HTML and two screenshots, for reference.

## Build
1. `node tools/extract.js <design.html> tree.json` reads the design (rules, hovers, pseudo elements, three breakpoints).
2. `python3 tools/build.py tree.json live [publish]` turns it into V4 widgets and writes post 375429. Without `publish` it stays a draft.
   `test` mode needs a page id in `TEST_ID.txt`.
3. `node tools/compare.js <design.html> build/map_live.json <width> <url> [shot.png]` lists every box that differs from the design.
4. `node tools/behave.js <url> <0|1|2|3|rest>` checks hovers, FAQ, checkbox, links. It never submits the form.

After publishing, clear Elementor's cache, or pages briefly show without their styles.
Yoast strips preview tokens from URLs, so anonymous preview links return 404 for unpublished pages.

`media.json` maps the design's 13 images to their Media Library ids.

## Form
"Ophthalmology Free Billing Audit": saved in Submissions and emailed to the same three people as the earlier audit form.

## Known differences from the design
* Width: the design stops at 1240px. At the user's request the sections use the template's `parent-container` class instead
  (10% side margins, 5% up to 1440px), so they line up with the header. The five panels keep to the same width.
* Demo buttons carry `?utm_source=ophthalmology-billing-services`.
* Phone spacing (up to 767px) is tighter than the design at the user's request: 56px between sections, set in
  `tools/phone_spacing.py` (shared logic in `../neurosurgery/tools/phone.py`).
* The site's own header and footer are used, not the design's.
* Reason cards 2 and 3 are up to 48px shorter at tablet widths: the design equalises them with a script.
* Phone heading sizes (up to 767px) are smaller than the design at the user's request: h1 30px, h2 26px, h3 17-22px; same file as the phone spacing.
* Stacked layout (tablet and phone): the photo in "What Our Ophthalmology Billing Services Include" goes above its text at the user's request; the photo in "Busy Medical Staff" goes below its text, so it does not meet the photo that ends the subspecialty section.
* FAQ questions are 16px on phones (18px in the design), at the user's request.
* Running text and list items are 15px on phones (16 or 17px in the design), at the user's request. Smaller notes, form labels and codes keep their size; the bold titles of neurosurgery list items are 16px.
* Phone alignment (up to 767px): headings with their intro, buttons, figures, icon cards and reviews are centred at the user's request; checklists,
  code tables, steps, cause / fix lists, questions and form fields stay left. See `CENTER` in the same file.
* Drug table on phones: name on top, the four values in two columns (the design's single column left the right half empty).
* FAQ: only the six questions of https://medcaremso.com/specialties/ophthalmology-billing-services/ (`faqs.json`), at the user's request; the design file had eight. Revision 413234 is the page just before that. Tool: `ophthalmology/tools/faq.py`.
* FAQ answers fill the card up to the + icon at every width (the design stops them at 980px), at the user's request.

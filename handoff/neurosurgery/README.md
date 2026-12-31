# Neurosurgery Billing Services

Live: https://medcaredemo.online/medcare/specialties/neurosurgery-billing-services/ (specialties post 375445). Built from the HTML design as native Elementor V4 widgets.

- `backup/` the page as it was: structure, content, rendered HTML, two screenshots. **Restore point: revision 411938** (tested, all 13 sections come back identical): `python3 tools/tryrestore.py 411938` puts it back as a draft copy, then publish.
- `media.json`, `assets/` seven photos in the Media Library; the four product icons are the ones uploaded for ophthalmology.
- `build/payload.json` what was sent, `build/map_live.json` element ids.
- `tools/build.py <tree.json> live publish` builds the page. It uses `../ophthalmology/tools/convert.py` (and `extract.js`, `compare.js`, `behave.js`) and holds only what differs here: section names, hover effects for the new blocks, full-width classes. Demo buttons carry `?utm_source=neurosurgery-billing-services`. Request the page twice after publishing so its styles are generated.

Notes
- Content width follows the site template (`parent-container`), not the design's 1240px.
- The site has `p{margin-block-end:0 !important}`, so `tidy()` turns bottom margins of paragraphs into padding or the next element's top margin.
- Audit form: saved in Elementor submissions and emailed to the same three people as the ophthalmology form. It has not been test-submitted.
- `data-oph` is the hook for the few page-level phone rules, shared with ophthalmology.
* Phone spacing (up to 767px) is tighter than the design at the user's request: 56px between sections, set in `tools/phone.py`.
  It also zeroes the 7% top/bottom padding that `parent-container` adds on phones.
* Phone heading sizes (up to 767px) are smaller than the design at the user's request: h1 30px, h2 26px, h3 17-22px; same file as the phone spacing.
* Stacked layout (tablet and phone): the photos in "Why Neurosurgery Billing Is Different" and "Medical Billing for Neurosurgery Practices of Every Size" go above their text, at the user's request.
* FAQ questions are 16px on phones (18px in the design), at the user's request.
* Running text and list items are 15px on phones (16 or 17px in the design), at the user's request. Smaller notes, form labels and codes keep their size; the bold titles of neurosurgery list items are 16px.
* Phone alignment (up to 767px): headings with their intro, buttons, figures, icon cards and reviews are centred at the user's request; checklists,
  code tables, steps, cause / fix lists, questions and form fields stay left. See `CENTER` in the same file.
* FAQ: the six questions of https://medcaremso.com/specialties/neurosurgery-billing-services/ word for word (`faqs.json`, `../ophthalmology/tools/faq.py`), at the user's request, in place of the design file's eight. Revision 413231 is the page just before that.
* FAQ answers fill the card up to the + icon at every width (the design stops them at 980px), at the user's request.
* The heading "What We Bill for Neurologists" now reads "Neurology Billing and Coding Services We Provide", at the user's request (set in `build.py`).

# White paper: Where automation stops and accountability starts (post 412831)

Post type `whitepaper`, **published** on the demo site: https://medcaredemo.online/medcare/whitepapers/where-automation-stops-and-accountability-starts/
Built in Elementor V4 from *MedCare MSO White Paper Design - White Paper Inner Page.html* (copy word for word; the design's header and footer are not built).

- **Layout:** page template `elementor_header_footer` (Elementor Full Width). That also keeps the shared "White Paper Single Page" template (384945) off this post; the template itself and the other white papers are unchanged.
- **Sections:** hero (`s-hero`), introduction + takeaways + sticky download form (`#summary`, `#download`), demo band (`#callback`).
- **Classes:** `parent-container`, `heading-main`, `specialties-heading`, `global-text`; the rest is local. `heading-main` sets px line-heights per breakpoint, so the H1 repeats `line-height` in every media block.
- **Helper widget** (`whp-page-js`, last element): smooth scroll, form "thank you" state replaces the form, reduced motion, and hides the footer's orange "Schedule a free Demo" strip on this page only (it repeats the demo band word for word).
- **Icons:** base64 SVG in pseudo-elements; the Media Library refuses SVG uploads.
- **Media:** cover 412827, page 10 412828, page 20 412829, thumbnail / featured image 412830 (cropped from the cover).

- **Download:** the form's redirect action opens media 412847 (`PDF_URL` in `tools/whp.py`). Checked in a browser with the submission answered locally, so nothing was sent.

## Open items
- The cover image and "Published" line on the page say October 2026; the PDF cover says December 2026.
- The PDF's last page links to medcaremso.com/demo, which returns 404.
- ACF fields for the archive card (`thumbnail_image` = 412830, `thumbnail_text`, `download_link`) can only be set in the WordPress editor: they are not in REST and XML-RPC silently drops them.
- The form has not been test-submitted: it emails the same three recipients as the other white papers.

## Rebuild
`python3 tools/build.py [dry] [--publish]` (overwrites editor changes; backs up the stored data first).

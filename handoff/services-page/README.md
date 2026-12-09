# Services page (3943): Telehealth Billing Services tab

`tools/add_telehealth_tab.py IMAGE_ID IMAGE_URL` adds "Telehealth Billing Services" as the 13th (last) tab of the nested-tabs widget (`services-nav-tabs`):
- The new content copies the last tab: heading, text, a Learn More button linking to page 411943, and the image.
- The image is `assets/tab-telehealth-billing.webp` (27 KB, media 412478, alt text set). It is drawn from `assets/tab-telehealth-billing.svg` in the existing illustrations' palette.
- The old hover `<script>` hard-coded 12 tab IDs. It is replaced with one generic handler that uses each title's `aria-controls`, so any number of tabs works.

The page data before the change is in `backup/`.

Status: live. Elementor "Clear Files & Data" was run with the user's OK (9 Dec 2026). All 13 tabs then passed a hover test on the live page.

## Hero: one banner image (`tools/hero_single_image.py`)
- **Removed:** the container's background image `service-banner01.webp` (381172), which was used on desktop.
- **Shown everywhere:** the image widget `services-bnner-girl.webp` (381197), previously mobile only.
  - Above 880px it is pinned bottom-right at 100% of the banner height: 90% at 1440px and below, 83% at 1200px and below, 75% at 1024px and below. These match the old look.
  - On phones it stays below the text with its existing widths.
- **Unchanged:** the text, padding and background colour. The headings sit above the image (z-index).
- **Live:** published, and Elementor's cache was cleared again so the change shows on the front end.

# Services page (3943): Telehealth Billing Services tab

`tools/add_telehealth_tab.py IMAGE_ID IMAGE_URL` adds "Telehealth Billing Services" as the 13th (last) tab of the nested-tabs widget (`services-nav-tabs`):
- The new content copies the last tab: heading, text, a Learn More button linking to page 411943, and the image.
- The image is `assets/tab-telehealth-billing.webp` (27 KB, media 412478, alt text set). It is drawn from `assets/tab-telehealth-billing.svg` in the existing illustrations' palette.
- The old hover `<script>` hard-coded 12 tab IDs. It is replaced with one generic handler that uses each title's `aria-controls`, so any number of tabs works.

The page data before the change is in `backup/`.

Status: the data is saved, but the live page still served the old cached render. It needs Elementor's "Clear Files & Data" (awaiting the user's OK).

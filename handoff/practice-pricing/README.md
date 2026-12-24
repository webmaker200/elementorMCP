# Pricing page (practice site)

- **Page:** "Pricing", post ID 2138, slug `pricing`, template Elementor Canvas, **published** at https://medcaredemo.online/practice/pricing/
- **Editor:** https://medcaredemo.online/practice/wp-admin/post.php?post=2138&action=elementor
- **Design reference:** the portfolio page, post ID 1782. The header, process steps, FAQ, contact form and footer are cloned from it; the new sections use its fonts, colours and spacing.
- **Content source:** the "WordPress Website Pricing and Package Strategy" document.

## Files

| File | What it does |
| --- | --- |
| `tools/pricing.py` | Generates the whole page. Edit text and prices here. |
| `tools/deploy.py` | Creates the draft if `POST_ID.txt` is missing, then rebuilds it. `deploy.py dry` validates only. It never publishes, so changes to the live page stay staged until published. |
| `tools/link.py` | Adds the Pricing link to the portfolio page's desktop and mobile menus. Already run and published. |
| `tools/mcpc.py` | Small MCP client. Reads the login from `~/.claude.json`; no credentials are stored here. |
| `tools/preview.py` | Renders the page to local HTML for checking the layout. |
| `build/reference_1782.json` | Structure and styles copied from the portfolio page. |
| `build/resolved.xml` | The structure WordPress saved, with element IDs. |

`deploy.py` replaces everything on the page, so edits made in the Elementor editor are lost if it is run again.

## Things to know

- The host's firewall (Imunify360) refuses automated requests on and off. The client retries four times, then stops.
- Before publishing, one preview render was cut off right after `<body>` and another took 28 seconds. After publishing, the page loads fully in about 2.5 seconds.
- Menu and footer links are root-relative (`/contact/`, `/pricing/`), as on the portfolio page. They do not include the demo host's `/practice/` folder, so they do not work there. The Pricing link on the portfolio page uses the full demo address instead; change it when the site moves to its own domain.
- Speed optimization is listed as "From $249", from the document's launch-price table. Its add-on table says $250 to $600.

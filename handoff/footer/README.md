# Site footer (template 592)
On phones the link row (Privacy Policy, Return Policy, ...; widget 485d4b8) is pulled 24px past its box on each side, while the
footer has only 5% side space there. Every page became 3-6px wider than the screen and scrolled sideways.
Fix: its box (6a38a88) has `overflow: hidden` up to 767px. Nothing else in the footer was changed.

* `tools_fix_link_row.py` applies it, `tools_fix_link_row.py undo` takes it back. Revision before the change: 411185.
* `backup/` holds the footer's structure and content before the change.
* The two specialty pages (ophthalmology, neurosurgery) also carry the same rule in their page CSS; it is harmless and no longer needed.

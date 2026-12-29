# White papers library (archive)

Live: https://medcaredemo.online/medcare/whitepapers/ (demo site)

| Template | ID | What it is |
| --- | --- | --- |
| White Papers Library Archive | 412888 | Archive, condition: White Papers archive |
| White Papers Library – Featured Banner | 412887 | Loop item: the newest paper |
| White Papers Library – Card | 412886 | Loop item: one paper in the grid |
| White Paper Archive (old) | 384914 | Kept, no display condition |

- Banner = Loop Grid, 1 post, newest first. Library = Loop Grid, all papers, newest first (the newest is in both).
- Dynamic: title, link, date, featured image, ACF `thumbnail_image` / `thumbnail_text`. Without those two, the featured image / excerpt is used.
- Custom fields per paper: `white_paper_category` (chip and filter), `white_paper_stat` + `white_paper_stat_label` (figure; the date shows if empty),
  and for the banner `white_paper_stat_2`, `_2_label`, `_3`, `_3_label`. `tools/fields.py` filled them from the design.
- Filters, counts, "Show all", "No. N" and the "New" chip (90 days) are made by `tools/helper.html`, the HTML widget at the end of the archive. Without JS all cards show.
- The footer's orange demo strip is hidden on this page only (it repeats the demo band).

## Tools
- `build.py [dry] [simulate] [card banner archive]`: rebuilds templates, **overwriting edits made in Elementor**. `simulate` shifts the banner by one post,
  as if a newer paper existed; it changes the live page, so run again without it.
- `conditions.py new|old`: switches which archive template is live (`old` = roll back).

## Pitfalls
- `elementor-manage-site-parts` with `conditions: []` stores `include/general` (every archive), not "none". See `conditions.py`.
- `elementor-build-composition` answers "Could not save document" on these theme templates and saves unreliably; `build.py` composes on a temporary draft page.
- Saving `_elementor_data` over REST leaves Elementor's element cache stale: clear the cache after.
- An empty `acf-image` prints `<img>` with no `src`, so fallbacks must test for the missing attribute.
- `white_paper_category`, `white_paper_stat` and `white_paper_stat_label` are now ACF fields, edited in WP admin. ACF hides them from XML-RPC, and the group is not
  shown in REST, so they can't be read or written remotely. Don't run `tools/fields.py` again: it would see them as missing.

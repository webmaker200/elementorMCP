# Case studies library (archive)

Live: https://medcaredemo.online/medcare/case-studies/ (demo site). Built like `../white-papers-archive`, whose blocks it shares.

| Template | ID | What it is |
| --- | --- | --- |
| Case Studies Library Archive | 412959 | Archive, condition: Case Studies archive |
| Case Studies Library – Featured Banner | 412957 | Loop item: the newest study |
| Case Studies Library – Card | 412958 | Loop item: one study in the grid |
| Case Studies Library – Banner Floating Card | 412956 | Loop item: the moving glass card on the banner photo |
| Case Studies Archive (old) | 390340 | Kept, no display condition |

- Three Loop Grids: floating card (one chosen study, `HERO_STUDY` in `build.py`), featured banner (1 newest), library (all, newest first).
- Dynamic: title, link, date, featured image, ACF `thumbnail_image` / `thumbnail_text`, and `case_study_*` custom fields: `client`, `tag` (chip),
  `category` (filter tab), `from`, `stat`, `stat_label`, `stat_note`, `period`, `stat_2`, `stat_2_label`, `stat_3`, `stat_3_label`, `summary`.
- `acf-case-study-fields.json` gives those fields editing boxes (ACF import; same names, so stored values are picked up).
  After the import ACF hides them from XML-RPC, so don't run `tools/fields.py` again.
- Fallbacks: card photo = thumbnail, else featured image (banner the other way round); card text = thumbnail text, else summary. Empty fields leave no gap.
- Tabs, counts, "Show all" and the "New" chip (30 days) come from `tools/helper.html`; tabs ignore capital letters.
- The design also lists ODAT Services, which has no post on the demo site.

## Tools
- `build.py [dry] [simulate] [hero card banner archive]`: rebuilds templates, **overwriting edits made in Elementor**. `simulate` shifts the banner by one post on the live page; run again without it.
- `conditions.py new|old`: which archive template is live (`old` = roll back).

# Publish Blog page

Page 412587 — https://medcaredemo.online/medcare/publish-blog/ (password protected, noindex/nofollow)

`python3 tools/create_page.py --password PW` creates the page the first time and updates it afterwards.

- Elementor Pro Form "Publish Blog Request": actions **Collect Submissions** (Elementor > Submissions), **Webhook** (Make.com, advanced data on) and **Email**
  (sent to the site admin address; change the recipient in the form's Email action if needed).
- Category options are read from the live blog categories (Uncategorized left out) each time the script runs.
- Fields: Post Title*, Post Slug, Post Category*, Meta Title*, Meta Description*, Content Sheet / Google Doc Link*,
  Featured Image (upload, jpg/png/webp, 2 MB), Featured Image Alt Text, Author (dropdown of site authors), Publish Option*, Publish Date.
- The form collects requests; it does not create the WordPress post by itself.

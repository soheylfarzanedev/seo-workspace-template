# 13-media
**EN:** Single home for media we produce/use, so nothing is re-processed or re-analyzed.
- `library/` (**git-ignored**, local only): optimized files that are (or will be) on the server — `images/`, `videos/`, `posters/`, `banners/`. Upload from here; never re-export from `02-media-source/`.
- `MEDIA-MAP.csv`: map of the WordPress media library (ID, URL, size, title, alt, caption, parent, **posts using it**). Re-export after uploads (see `01-site-docs/CONNECT.md`). Look up an image here instead of opening/analyzing it.
- `local-files.csv`: local file in `library/` ↔ WP attachment ID/URL (`uploaded` / `not-uploaded`).
- `source-to-web.csv`: raw source file → optimized web file.
- Add a short `description` of an image's content in `MEDIA-DESCRIPTIONS.csv` once, then reuse.

**FA:** محل واحد رسانه‌ها تا هیچ‌چیز دوباره پردازش یا تحلیل نشود. پوشه `library/` در Git نیست؛ نقشه گالری وردپرس (`MEDIA-MAP.csv`) شناسه، آدرس، alt و صفحات استفاده‌کننده را نگه می‌دارد. به‌جای باز کردن تصویر، اینجا جستجو کن. توضیح محتوای هر تصویر یک‌بار در `MEDIA-DESCRIPTIONS.csv` ثبت شود.

[English](../en/13-media.md) · [فارسی](../fa/13-media.md) · [العربية](../ar/13-media.md)

# 13-media

## هدف
یک محل واحد برای رسانه‌هایی که تولید یا استفاده می‌کنیم تا هیچ چیز دوباره پردازش یا تحلیل نشود.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `library/` (**خارج از Git**، فقط محلی) — فایل‌های بهینه‌شده‌ای که روی سرور هستند یا خواهند بود: `images/`، `videos/`، `posters/`، `banners/`. آپلود از اینجا انجام شود و هرگز دوباره از `02-media-source/` خروجی نگیر.
- `MEDIA-MAP.csv` — نقشه کتابخانه رسانه وردپرس. ستون‌ها: `id, filename, url, mime, kb, width, height, title, alt, caption, parent_id, parent_title, used_in_posts, date`
- `local-files.csv` — فایل محلی در `library/` ↔ شناسه و آدرس attachment وردپرس، با وضعیت `uploaded` یا `not-uploaded`.
- `source-to-web.csv` — فایل خام ↔ فایل بهینه وب (`source, web_file`).
- `MEDIA-DESCRIPTIONS.csv` — توضیح محتوای هر تصویر (`wp_id, description, tags`).

## چطور استفاده کنیم
- بعد از هر آپلود، `MEDIA-MAP.csv` را دوباره export کن (`04-our-work/scripts/export_media_map.php`؛ روش اتصال در `01-site-docs/CONNECT.md`).
- به‌جای باز کردن یا تحلیل تصویر، آن را در نقشه جستجو کن.
- توضیح محتوای هر تصویر را فقط یک‌بار در `MEDIA-DESCRIPTIONS.csv` بنویس و بعد دوباره استفاده کن.

## نکات
- فایل‌های با وضعیت `uploaded` را دوباره منتقل نکن.
- برای بررسی کلی کتابخانه از `templates/media-audit.md` استفاده کن.

---

[← بازگشت به فهرست](index.md)

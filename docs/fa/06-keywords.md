[English](../en/06-keywords.md) · [فارسی](../fa/06-keywords.md) · [العربية](../ar/06-keywords.md)

# 06-keywords

## هدف
فهرست اصلی کلمات کلیدی، خوشه‌بندی، اولویت‌ها و تاریخچه تغییر هدف‌گذاری.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `keywords.csv` — فهرست اصلی. ستون‌ها: `keyword, lang, intent, cluster, target_url, volume, difficulty, priority, status, current_pos, notes`
- `keyword-changes.csv` — تاریخچه هر تغییر در کلمه یا صفحه هدف. ستون‌ها: `date, keyword, change, from, to, reason`

## چطور پر کنیم
- برای هر کلمه زبان، نیت جستجو (intent)، خوشه، صفحه هدف، اولویت و وضعیت را ثبت کن.
- رتبه فعلی (`current_pos`) را از GSC یا `10-rankings/` بگیر.
- هر وقت کلمه یا صفحه هدف عوض شد، یک ردیف در `keyword-changes.csv` با دلیل اضافه کن.

## نکات
- `volume` و `difficulty` را **فقط از یک ابزار واقعی** پر کن، هرگز حدسی؛ تا زمان اندازه‌گیری خالی بگذار.
- هر کلمه باید یک صفحه هدف روشن داشته باشد تا cannibalization پیش نیاید.

---

[← بازگشت به فهرست](index.md)

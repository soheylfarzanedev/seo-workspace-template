[English](../en/09-links.md) · [فارسی](../fa/09-links.md) · [العربية](../ar/09-links.md)

# 09-links

## هدف
مدیریت لینک‌های داخلی، بک‌لینک‌های خارجی و فرصت‌های لینک‌سازی.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `internal-links.csv` — لینک داخلی از مبدأ به مقصد با anchor. ستون‌ها: `source_url, target_url, anchor, added, notes`
- `backlinks.csv` — لینک‌های خارجی با قدرت قوی/ضعیف (strong/weak) و وضعیت. ستون‌ها: `source_url, target_url, anchor, type, strength, status, first_seen, notes`
- `link-opportunities.csv` — جاهایی که می‌توان لینک گرفت یا اصلاح کرد. ستون‌ها: `opportunity, target_url, type, effort, priority, status, notes`

## چطور پر کنیم
- هر لینک داخلی که اضافه می‌کنی را با تاریخ `added` ثبت کن.
- برای بک‌لینک‌ها `strength` را strong یا weak بگذار و تاریخ اولین مشاهده را بنویس.
- فرصت‌ها را با میزان تلاش و اولویت مرتب کن.

## نکات
- نمودار لینک داخلی خروجی `crawl_site.py` (`internal-link-graph.csv`) برای پیدا کردن صفحات یتیم مفید است.

---

[← بازگشت به فهرست](index.md)

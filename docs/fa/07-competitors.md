[English](../en/07-competitors.md) · [فارسی](../fa/07-competitors.md) · [العربية](../ar/07-competitors.md)

# 07-competitors

## هدف
فهرست رقبا و تحلیل عمیق هر رقیب برای پیدا کردن شکاف‌های محتوایی و فرصت‌ها.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `competitors.csv` — ستون‌ها: `domain, type, city, strengths, weaknesses, notes, last_analyzed`
- `analyses/<domain>.md` — یک تحلیل عمیق برای هر رقیب (صفحات برتر، کلمات، بک‌لینک‌ها، شکاف محتوایی)

## چطور پر کنیم
1. رقیب را با دامنه و نوع در `competitors.csv` ثبت کن.
2. برای رقبای مهم، قالب `templates/competitor-analysis.md` را در `analyses/<domain>.md` کپی کن و پر کن: نوع/شهر، صفحات و کلمات برتر، پروفایل بک‌لینک (قوی/ضعیف)، شکاف‌های محتوایی و اقدام‌های ما.
3. تاریخ آخرین بررسی را در `last_analyzed` بنویس.

## نکات
- شکاف‌های محتوایی را به `08-content/content-plan.csv` و فرصت‌های لینک را به `09-links/link-opportunities.csv` منتقل کن.
- برای تحلیل نتایج جستجو از `templates/serp-analysis.md` استفاده کن.

---

[← بازگشت به فهرست](index.md)

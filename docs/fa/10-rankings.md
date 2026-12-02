[English](../en/10-rankings.md) · [فارسی](../fa/10-rankings.md) · [العربية](../ar/10-rankings.md)

# 10-rankings

## هدف
نگهداری اسنپ‌شات‌های دوره‌ای Search Console و ردیابی رتبه هر کلمه در طول زمان.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `gsc-snapshots/YYYY-MM-DD-summary.md` — اسنپ‌شات دوره‌ای GSC.
- `rank-tracking.csv` — ستون‌ها: `date, keyword, lang, url, position, clicks, impressions, source`

## چطور پر کنیم
- در بازه‌های ثابت (مثلاً ماهانه) یک اسنپ‌شات GSC با تاریخ در نام فایل ذخیره کن.
- برای کلمات مهم یک ردیف تاریخ‌دار در `rank-tracking.csv` بنویس و منبع داده را در `source` ثبت کن.

## نکات
- اعداد را با اعداد پایه در `05-goals/GOALS.md` مقایسه کن.
- بعد از هر تغییر مهم، اثر آن را با همین داده‌ها و ورودی changelog بسنج.

---

[← بازگشت به فهرست](index.md)

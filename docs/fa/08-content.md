[English](../en/08-content.md) · [فارسی](../fa/08-content.md) · [العربية](../ar/08-content.md)

# 08-content

## هدف
موجودی محتوای سایت، برنامه تولید محتوا و پیش‌نویس‌های متنی.

## چه فایل‌هایی اینجا قرار می‌گیرد
- `content-inventory.csv` — همه نوشته‌ها و صفحات سایت زنده؛ خروجی خودکار از وردپرس با `04-our-work/scripts/export_content_inventory.php`.
- `content-plan.csv` — محتوای برنامه‌ریزی‌شده یا در حال کار. ستون‌ها: `id, keyword, lang, title, target_url, type, status, owner, due, published, expected_result, notes`
- `drafts/` — پیش‌نویس‌های متنی (Markdown).

## چطور پر کنیم
- موجودی را با اسکریپت export بساز و دستی ویرایش نکن؛ هر بار دوباره export بگیر.
- هر محتوای جدید را با کلمه هدف، زبان، صفحه هدف، وضعیت و نتیجه مورد انتظار در `content-plan.csv` ثبت کن.

## نکات
- فقط متن اینجا نگه داشته می‌شود؛ رسانه به `13-media/` تعلق دارد.
- برای طرح ادغام صفحات هم‌پوشان از `templates/merge-plan.md` استفاده کن.

---

[← بازگشت به فهرست](index.md)

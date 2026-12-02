[English](../en/08-content.md) · [فارسی](../fa/08-content.md) · [العربية](../ar/08-content.md)

# 08-content: المحتوى

## الغرض
جرد المحتوى الحالي وتخطيط الجديد وحفظ المسودات النصية.

## الملفات
- `content-inventory.csv`: كل مقالة وصفحة على الموقع الحي (يُصدَّر تلقائيًا من WordPress).
- `content-plan.csv`: القطع المخططة أو قيد التنفيذ. الأعمدة: `id, keyword, lang, title, target_url, type, status, owner, due, published, expected_result, notes`.
- `drafts/`: مسودات نصية بصيغة Markdown.

## كيف تستخدمه
1. حدّث الجرد من الموقع الحي عند الحاجة لبيانات جديدة.
2. سجّل كل قطعة مخططة في `content-plan.csv` مع كلمتها والنتيجة المتوقعة.
3. اكتب المسودات في `drafts/`.

## نصائح
- **لا وسائط هنا**؛ مكانها [13-media.md](13-media.md). المتتبَّع في Git هو النص فقط.
- اسأل قبل نشر أي محتوى على الموقع الحي.

---

[العودة إلى الفهرس](index.md)

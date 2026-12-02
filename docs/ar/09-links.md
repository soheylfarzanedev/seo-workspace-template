[English](../en/09-links.md) · [فارسی](../fa/09-links.md) · [العربية](../ar/09-links.md)

# 09-links: الروابط

## الغرض
توثيق الروابط الداخلية والخلفية وفرص بناء الروابط.

## الملفات
- `internal-links.csv`: الروابط الداخلية (المصدر ← الهدف، نص الرابط (anchor)). الأعمدة: `source_url, target_url, anchor, added, notes`.
- `backlinks.csv`: الروابط الخارجية مع قوتها (قوية/ضعيفة) وحالتها. الأعمدة: `source_url, target_url, anchor, type, strength, status, first_seen, notes`.
- `link-opportunities.csv`: أماكن كسب الروابط أو إصلاحها. الأعمدة: `opportunity, target_url, type, effort, priority, status, notes`.

## نصائح
- سجّل تاريخ إضافة كل رابط داخلي في عمود `added`.
- دوّن أي تغيير في الروابط في [12-changelog.md](12-changelog.md).

---

[العودة إلى الفهرس](index.md)

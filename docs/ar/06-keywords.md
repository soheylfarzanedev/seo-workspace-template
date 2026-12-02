[English](../en/06-keywords.md) · [فارسی](../fa/06-keywords.md) · [العربية](../ar/06-keywords.md)

# 06-keywords: الكلمات المفتاحية

## الغرض
قائمة الكلمات المفتاحية الرئيسية وتاريخ تغييراتها.

## الملفات
- `keywords.csv`: القائمة الرئيسية. الأعمدة: `keyword, lang, intent, cluster, target_url, volume, difficulty, priority, status, current_pos, notes` (المجموعة، النية، الصفحة الهدف، الأولوية، الحالة، الترتيب الحالي).
- `keyword-changes.csv`: تاريخ كل تغيير في كلمة أو هدف. الأعمدة: `date, keyword, change, from, to, reason`.

القالبان الفارغان في `templates/`.

## كيف تملؤها
- أضف صفًا لكل كلمة مع لغتها ونيتها ومجموعتها وصفحتها الهدف.
- عند تغيير هدف كلمة أو أولويتها، دوّن ذلك في `keyword-changes.csv` مع السبب.

## نصائح
- **املأ الحجم (volume) والصعوبة (difficulty) من أداة حقيقية فقط، ولا تخمّنهما أبدًا.** اتركهما فارغين حتى تُقاسا.
- اربط كل كلمة بصفحة هدف واحدة لتجنّب التنافس بين الصفحات (انظر `merge-plan.md` في [templates.md](templates.md)).

---

[العودة إلى الفهرس](index.md)

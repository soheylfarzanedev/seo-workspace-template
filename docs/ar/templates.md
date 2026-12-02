[English](../en/templates.md) · [فارسی](../fa/templates.md) · [العربية](../ar/templates.md)

# templates: القوالب

## الغرض
ملفات فارغة بصف عناوين. انسخها إلى فضاء عمل موقع جديد.

## ملفات CSV
| الملف | الأعمدة | يُستخدم في |
|---|---|---|
| `keywords.csv` | `keyword, lang, intent, cluster, target_url, volume, difficulty, priority, status, current_pos, notes` | [06-keywords.md](06-keywords.md) |
| `keyword-changes.csv` | `date, keyword, change, from, to, reason` | [06-keywords.md](06-keywords.md) |
| `competitors.csv` | `domain, type, city, strengths, weaknesses, notes, last_analyzed` | [07-competitors.md](07-competitors.md) |
| `content-plan.csv` | `id, keyword, lang, title, target_url, type, status, owner, due, published, expected_result, notes` | [08-content.md](08-content.md) |
| `internal-links.csv` | `source_url, target_url, anchor, added, notes` | [09-links.md](09-links.md) |
| `backlinks.csv` | `source_url, target_url, anchor, type, strength, status, first_seen, notes` | [09-links.md](09-links.md) |
| `link-opportunities.csv` | `opportunity, target_url, type, effort, priority, status, notes` | [09-links.md](09-links.md) |
| `rank-tracking.csv` | `date, keyword, lang, url, position, clicks, impressions, source` | [10-rankings.md](10-rankings.md) |

## ملفات Markdown
| الملف | الغرض |
|---|---|
| `audit.md` | تقرير تدقيق: النتائج، الأثر، خطة الإصلاح، التحقق |
| `competitor-analysis.md` | تحليل منافس: النوع/المدينة، أفضل الصفحات والكلمات، ملف الروابط، فجوات المحتوى، الإجراءات |
| `media-audit.md` | تدقيق مكتبة الوسائط: الحجم الإجمالي/العدد/الفيديوهات، الصور فوق 500 KB، المرفقات غير المستخدمة، alt المفقود |
| `merge-plan.md` | خطة دمج الصفحات ومعالجة التنافس بينها (المستوى 1: دمج مع 301 لنفس النية؛ المستوى 2: إبقاء الصفحتين مع التمييز والربط) وقائمة تنفيذ |
| `serp-analysis.md` | تحليل نتائج البحث: الاستعلام، ظهورنا، من يتصدر، الأنماط التي نقتبسها، القراءة الاستراتيجية |

## كيف تستخدمها
انسخ الملف إلى المجلد المناسب، واحتفظ بصف العناوين كما هو (UTF-8 وفاصلة عادية).

---

[العودة إلى الفهرس](index.md)

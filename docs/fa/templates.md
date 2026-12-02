[English](../en/templates.md) · [فارسی](../fa/templates.md) · [العربية](../ar/templates.md)

# templates

## هدف
فایل‌های خالی همراه با ردیف عنوان برای شروع یک سایت جدید. آن‌ها را به فضای کاری سایت کپی کن و پر کن.

## قالب‌های CSV
| فایل | کاربرد | ستون‌ها |
|---|---|---|
| `keywords.csv` | فهرست اصلی کلمات (`06-keywords/`) | `keyword, lang, intent, cluster, target_url, volume, difficulty, priority, status, current_pos, notes` |
| `keyword-changes.csv` | تاریخچه تغییر کلمات (`06-keywords/`) | `date, keyword, change, from, to, reason` |
| `competitors.csv` | فهرست رقبا (`07-competitors/`) | `domain, type, city, strengths, weaknesses, notes, last_analyzed` |
| `content-plan.csv` | برنامه محتوا (`08-content/`) | `id, keyword, lang, title, target_url, type, status, owner, due, published, expected_result, notes` |
| `internal-links.csv` | لینک‌های داخلی (`09-links/`) | `source_url, target_url, anchor, added, notes` |
| `backlinks.csv` | بک‌لینک‌ها (`09-links/`) | `source_url, target_url, anchor, type, strength, status, first_seen, notes` |
| `link-opportunities.csv` | فرصت‌های لینک‌سازی (`09-links/`) | `opportunity, target_url, type, effort, priority, status, notes` |
| `rank-tracking.csv` | ردیابی رتبه (`10-rankings/`) | `date, keyword, lang, url, position, clicks, impressions, source` |

## قالب‌های Markdown
| فایل | کاربرد |
|---|---|
| `audit.md` | گزارش ممیزی: Findings، Impact، Fix plan، Verification (`11-audits/`) |
| `competitor-analysis.md` | تحلیل یک رقیب: نوع/شهر، صفحات و کلمات برتر، بک‌لینک‌ها، شکاف‌های محتوایی، اقدام‌ها (`07-competitors/analyses/`) |
| `serp-analysis.md` | تحلیل نتایج جستجوی یک موضوع: دید ما، چه کسانی رتبه دارند، الگوهای قابل تقلید، جمع‌بندی راهبردی |
| `merge-plan.md` | طرح ادغام صفحات و رفع cannibalization: روش، Tier 1 (ادغام + 301)، Tier 2 (حفظ هر دو + تمایز و لینک‌دهی)، چک‌لیست اجرا |
| `media-audit.md` | ممیزی کتابخانه رسانه: حجم کل، تصاویر بالای ۵۰۰ کیلوبایت، فایل‌های بلااستفاده، alt ناقص |

## نکات
- ردیف عنوان CSV را تغییر نده تا اسکریپت‌ها و ابزارها درست کار کنند.
- در طرح ادغام، وضعیت را در عنوان به‌روز کن: PROPOSED، APPROVED یا DONE.

---

[← بازگشت به فهرست](index.md)

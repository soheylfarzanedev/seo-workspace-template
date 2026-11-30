# SEO Workspace Template / قالب فضای کاری سئو

> 🇬🇧 English · [🇮🇷 فارسی در ادامه](#-فارسی)

## What this repo is
A **persistent SEO knowledge base + work log** for one website (works great with WordPress + Rank Math/Polylang, but not tied to it).
Instead of re-auditing the site, server and Google Search Console every time, we store goals, keyword research,
competitor analysis, content inventory, link profile, ranking history and audits here — versioned in Git.
We only go back to the live site / server / GSC when we need **new** data.

## How to use this template
1. Click **Use this template** → create a **private** repo for your site.
2. Fill `01-site-docs/`, `05-goals/GOALS.md`; add data as you work.
3. Keep `NEXT-STEPS.md` and `12-changelog/` updated every session.

> Keep client data out of this public template — it must stay blank.

## Workflow (every session)
1. Read `NEXT-STEPS.md` (what to do now), `05-goals/GOALS.md` and the latest `12-changelog/CHANGELOG.md` entry.
2. Work: audit / research / write / fix.
3. **Update the matching files** (keywords, content, links, rankings, audits).
4. Append an entry to `12-changelog/CHANGELOG.md` (what changed, why, expected effect).
5. **Rewrite `NEXT-STEPS.md`**: list the prioritized tasks for the next session (never end a session without it).
6. `git add -A && git commit && git push`.

## Folder map
| Folder | Purpose | Tracked in Git |
|---|---|---|
| `01-site-docs/` | Site profile, stack, server layout, **how to connect** (SSH / WP-CLI / GSC) | ✅ |
| `02-media-source/` | Raw client media | ❌ ignored (heavy) |
| `03-raw-telegram-export/` | Raw chat export from the client | ❌ ignored (private) |
| `04-our-work/` | Scripts, banners, optimized media, server exports, notes | scripts + notes only |
| `05-goals/` | Goals, KPIs, expectations, baseline numbers | ✅ |
| `06-keywords/` | Keyword list, clusters, priorities, change history | ✅ |
| `07-competitors/` | Competitor list and per-competitor analyses | ✅ |
| `08-content/` | Content inventory, content plan, text drafts | ✅ (text only) |
| `09-links/` | Internal links, backlinks (strong/weak), link opportunities | ✅ |
| `10-rankings/` | GSC snapshots and rank tracking over time | ✅ |
| `11-audits/` | Technical/index/404/speed audits + raw data | ✅ |
| `12-changelog/` | Dated log of every change we make | ✅ |
| `13-media/` | Media library map (WP ID ↔ local file ↔ posts using it); `library/` holds optimized files (git-ignored) | map ✅ / files ❌ |
| `templates/` | Blank CSV/MD templates to start a new site | ✅ |

## Conventions
- Dates: `YYYY-MM-DD`. Language codes: `fa`, `en`, `de`.
- CSV files: UTF-8, comma-separated, header row required (see `templates/`).
- Never commit credentials, DB dumps or media. Secrets stay on the server / in the password manager.

---

## 🇮🇷 فارسی

### این مخزن چیست؟
یک **پایگاه دانش سئو و دفتر ثبت کارها** برای یک وب‌سایت (مناسب وردپرس، ولی وابسته به آن نیست).
به‌جای اینکه هر بار سایت، سرور و Search Console را از اول بررسی کنیم، اهداف، کلمات کلیدی، تحلیل رقبا،
موجودی محتوا، لینک‌ها، تاریخچه رتبه‌ها و ممیزی‌ها را اینجا با Git نگه می‌داریم. فقط برای **داده جدید** سراغ
سایت/سرور/GSC می‌رویم.

### نحوه استفاده
۱. دکمه **Use this template** را بزنید و یک مخزن **خصوصی** برای سایتتان بسازید.
۲. `01-site-docs/` و `05-goals/GOALS.md` را پر کنید.
۳. هر جلسه `NEXT-STEPS.md` و `12-changelog/` را به‌روز کنید.

> اطلاعات مشتری هرگز در این قالب عمومی قرار نگیرد.

### روال کار در هر جلسه
۱. `NEXT-STEPS.md` (کار بعدی)، `05-goals/GOALS.md` و آخرین ورودی `12-changelog/CHANGELOG.md` را بخوان.
۲. کار را انجام بده (ممیزی / تحقیق / تولید محتوا / رفع مشکل).
۳. **فایل‌های مربوط را به‌روز کن** (کلمات کلیدی، محتوا، لینک‌ها، رتبه‌ها، ممیزی‌ها).
۴. یک ورودی به `12-changelog/CHANGELOG.md` اضافه کن (چه چیزی تغییر کرد، چرا، اثر مورد انتظار).
۵. **`NEXT-STEPS.md` را بازنویسی کن**: کارهای اولویت‌دار جلسه بعد (هیچ جلسه‌ای بدون آن تمام نشود).
۶. commit و push.

### نقشه پوشه‌ها
| پوشه | کاربرد | در Git |
|---|---|---|
| `01-site-docs/` | مشخصات سایت، استک، ساختار سرور، **روش اتصال** (SSH / WP-CLI / GSC) | ✅ |
| `02-media-source/` | رسانه خام مشتری (تصویر/ویدیو) | ❌ حجیم، نادیده گرفته می‌شود |
| `03-raw-telegram-export/` | خروجی خام تلگرام مشتری | ❌ خصوصی |
| `04-our-work/` | اسکریپت‌ها، بنرها، رسانه بهینه‌شده، خروجی سرور، یادداشت‌ها | فقط اسکریپت و یادداشت |
| `05-goals/` | اهداف، KPI، انتظارات، اعداد پایه | ✅ |
| `06-keywords/` | لیست کلمات کلیدی، خوشه‌ها، اولویت، تاریخچه تغییرات | ✅ |
| `07-competitors/` | لیست رقبا و تحلیل هر رقیب | ✅ |
| `08-content/` | موجودی محتوا، برنامه محتوا، پیش‌نویس متنی | ✅ (فقط متن) |
| `09-links/` | لینک‌های داخلی، بک‌لینک (قوی/ضعیف)، فرصت‌های لینک‌سازی | ✅ |
| `10-rankings/` | اسنپ‌شات GSC و ردیابی رتبه در طول زمان | ✅ |
| `11-audits/` | ممیزی فنی/ایندکس/۴۰۴/سرعت و داده خام | ✅ |
| `12-changelog/` | سابقه تاریخ‌دار همه تغییرات | ✅ |
| `13-media/` | نقشه گالری وردپرس (شناسه ↔ فایل محلی ↔ صفحات استفاده‌کننده)؛ فایل‌های بهینه در `library/` (در Git نیست) | نقشه ✅ / فایل ❌ |
| `templates/` | قالب خالی CSV/MD برای شروع سایت جدید | ✅ |

### قراردادها
- تاریخ‌ها `YYYY-MM-DD`؛ کد زبان‌ها `fa`، `en`، `de`.
- فایل‌های CSV با UTF-8 و ردیف عنوان (نمونه در `templates/`).
- هرگز رمز، دامپ دیتابیس یا رسانه commit نشود.

## Scripts included / اسکریپت‌های آماده
`04-our-work/scripts/` has a sitemap crawler (`crawl_site.py`) and WordPress exporters (media map, content inventory) — see its README.

[English](../en/templates.md) · [فارسی](../fa/templates.md) · [العربية](../ar/templates.md)

# templates

**Purpose:** blank files with headers. Copy them into a new site workspace.

## CSV templates
| File | Used for | Columns |
|---|---|---|
| `keywords.csv` | [06-keywords](06-keywords.md) | keyword, lang, intent, cluster, target_url, volume, difficulty, priority, status, current_pos, notes |
| `keyword-changes.csv` | [06-keywords](06-keywords.md) | date, keyword, change, from, to, reason |
| `competitors.csv` | [07-competitors](07-competitors.md) | domain, type, city, strengths, weaknesses, notes, last_analyzed |
| `content-plan.csv` | [08-content](08-content.md) | id, keyword, lang, title, target_url, type, status, owner, due, published, expected_result, notes |
| `internal-links.csv` | [09-links](09-links.md) | source_url, target_url, anchor, added, notes |
| `backlinks.csv` | [09-links](09-links.md) | source_url, target_url, anchor, type, strength, status, first_seen, notes |
| `link-opportunities.csv` | [09-links](09-links.md) | opportunity, target_url, type, effort, priority, status, notes |
| `rank-tracking.csv` | [10-rankings](10-rankings.md) | date, keyword, lang, url, position, clicks, impressions, source |

## Markdown templates
| File | Used for |
|---|---|
| `competitor-analysis.md` | Per-competitor deep-dive: type/city, top pages and keywords, backlink profile, content gaps, actions |
| `serp-analysis.md` | SERP analysis for a topic: query visibility table, who ranks, patterns to copy, strategic reading |
| `audit.md` | Audit report: findings, impact, fix plan, verification ([11-audits](11-audits.md)) |
| `merge-plan.md` | Page merge / de-cannibalisation plan: tier 1 merge + 301, tier 2 differentiate, execution checklist |
| `media-audit.md` | Media library audit: total size/count/videos, images over 500 KB, unused attachments, missing alt text |

## Tips
- Keep the header row; CSV files are UTF-8, comma-separated.
- Keep the template files blank; never put client data in them.

---
[← Back to index](index.md)

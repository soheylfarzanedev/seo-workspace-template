[English](../en/09-links.md) · [فارسی](../fa/09-links.md) · [العربية](../ar/09-links.md)

# 09-links

**Purpose:** internal links, backlinks and link opportunities.

## Files
- `internal-links.csv`: `source_url, target_url, anchor, added, notes` (source to target, with anchor).
- `backlinks.csv`: `source_url, target_url, anchor, type, strength, status, first_seen, notes`. External links; strength is strong or weak.
- `link-opportunities.csv`: `opportunity, target_url, type, effort, priority, status, notes`. Where to earn or fix links.

## Tips
- `04-our-work/scripts/crawl_site.py` produces `internal-link-graph.csv`, which can feed the internal-links list.
- Record the date a backlink was first seen.

---
[← Back to index](index.md)

[English](../en/04-our-work.md) · [فارسی](../fa/04-our-work.md) · [العربية](../ar/04-our-work.md)

# 04-our-work

**Purpose:** things we build. Only scripts and notes are tracked in Git. Media goes to [13-media](13-media.md).

## Contents
- `scripts/`: code used on the site.
  - `crawl_site.py <base-url> <out-dir>`: crawls the sitemap; writes `pages-crawl.csv` (title, meta, H1, words, canonical, robots, links) and `internal-link-graph.csv`. Standard library only.
  - `export_media_map.php`: run with `wp eval-file`; writes `13-media/MEDIA-MAP.csv` (WordPress media library plus posts using each file).
  - `export_content_inventory.php`: run with `wp eval-file`; writes `08-content/content-inventory.csv`.
- `notes/`: scratch notes.
- Small server exports.

## Tips
- Keep scripts reusable and document how to run them in `scripts/README.md`.
- Never commit secrets or DB dumps.

---
[← Back to index](index.md)

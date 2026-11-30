# scripts
- `crawl_site.py <base-url> <out-dir>` — crawls the sitemap; writes `pages-crawl.csv` (title/meta/H1/words/canonical/robots/links) and `internal-link-graph.csv`. Stdlib only.
- `export_media_map.php` — `wp eval-file` → `13-media/MEDIA-MAP.csv` (WordPress media library + posts using each file).
- `export_content_inventory.php` — `wp eval-file` → `08-content/content-inventory.csv`.

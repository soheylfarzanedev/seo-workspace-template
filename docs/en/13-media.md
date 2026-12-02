[English](../en/13-media.md) · [فارسی](../fa/13-media.md) · [العربية](../ar/13-media.md)

# 13-media

**Purpose:** single home for media we produce or use, so nothing is re-processed or re-analyzed.

## Files
- `library/` (git-ignored, local only): optimized files that are or will be on the server: `images/`, `videos/`, `posters/`, `banners/`. Upload from here; never re-export from `02-media-source/`.
- `MEDIA-MAP.csv`: map of the WordPress media library: `id, filename, url, mime, kb, width, height, title, alt, caption, parent_id, parent_title, used_in_posts, date`. Re-export after uploads with `04-our-work/scripts/export_media_map.php` (see `01-site-docs/CONNECT.md`).
- `local-files.csv`: `local_path_in_library, kb, wp_id, wp_url, status` (`uploaded` / `not-uploaded`).
- `source-to-web.csv`: `source, web_file`. Raw source file to optimized web file.
- `MEDIA-DESCRIPTIONS.csv`: `wp_id, description, tags`.

## Tips
- Look an image up in `MEDIA-MAP.csv` instead of opening or analyzing it.
- Write an image's description once in `MEDIA-DESCRIPTIONS.csv`, then reuse it.
- Don't re-transfer files already marked `uploaded`.

---
[← Back to index](index.md)

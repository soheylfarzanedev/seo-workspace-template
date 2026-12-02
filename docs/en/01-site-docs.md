[English](../en/01-site-docs.md) · [فارسی](../fa/01-site-docs.md) · [العربية](../ar/01-site-docs.md)

# 01-site-docs

**Purpose:** site profile, stack, server layout and how to connect. Tracked in Git. Never put secrets here.

## Files
- `SITE-PROFILE.md`: owner/business, URL, CMS and version, languages, theme/builder, SEO plugin, multilingual plugin, hosting and server layout, key pages (IDs/URLs), content counts (posts/pages/media), notes and cautions.
- `CONNECT.md`: SSH alias, site path, how to run WP-CLI, Google Search Console property, other tools (names only).

## How to fill
- Fill every field of `SITE-PROFILE.md` once, then keep it current.
- In `CONNECT.md`, keep credentials in `~/.ssh/config`, server env files or a password manager. Reference the SSH alias (`ssh <alias>`), not the host/key.
- For WP-CLI, note whether it runs on the host or in a container, and use a shell function (not a variable) so it works in zsh.
- The GSC property is `sc-domain:<domain>` or a URL-prefix.

## Tips
- Record cautions such as "don't update plugins blindly".
- Other tools (analytics, rank tracker, backlink tool): names only.

---
[← Back to index](index.md)

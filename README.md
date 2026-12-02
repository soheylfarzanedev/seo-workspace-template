# SEO Workspace Template

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE) ![Template](https://img.shields.io/badge/GitHub-template-blue)

**English** · [فارسی](README.fa.md) · [العربية](README.ar.md)

> A Git-based SEO knowledge base and work log for one website, built to be read by humans **and AI agents** (Claude Code, Cursor, Codex). Stop re-auditing your site every session. Store what you learn and build on it.

## Why
Every SEO session usually starts the same way: re-crawl the site, re-pull Search Console, re-check competitors. This template keeps goals, keywords, competitors, content, links, rankings and audits in plain CSV/Markdown under version control. You only go back to the live site, server or GSC when you need **new** data.

## Quick start
1. Click **Use this template** and create a **private** repo for your site.
2. Fill `01-site-docs/` and `05-goals/GOALS.md`.
3. Each session: read `NEXT-STEPS.md`, work, update the matching files, add a `12-changelog/` entry, rewrite `NEXT-STEPS.md`, commit.

Works well with WordPress (Rank Math, Polylang) but is not tied to it. Keep client data out of this public template; it must stay blank.

## Example
See [`examples/demo-site/`](examples/demo-site/) for a filled-in workspace with fake data.

## Documentation
Full knowledge base in three languages: [English](docs/en/index.md) · [فارسی](docs/fa/index.md) · [العربية](docs/ar/index.md)

## Folder map
| Folder | Purpose |
|---|---|
| `01-site-docs/` | Site profile, stack, how to connect |
| `02-media-source/` | Raw client media (git-ignored) |
| `03-raw-telegram-export/` | Raw chat exports (git-ignored) |
| `04-our-work/` | Scripts, notes, server exports |
| `05-goals/` | Goals, KPIs, baseline |
| `06-keywords/` | Keyword list, clusters, history |
| `07-competitors/` | Competitor list & analyses |
| `08-content/` | Content inventory & plan |
| `09-links/` | Internal links, backlinks, opportunities |
| `10-rankings/` | GSC snapshots, rank tracking |
| `11-audits/` | Technical / index / speed audits |
| `12-changelog/` | Dated log of every change |
| `13-media/` | Media library map |
| `templates/` | Blank CSV/MD starters |

## Included scripts
`04-our-work/scripts/` has a sitemap crawler (`crawl_site.py`) and WordPress exporters (media map, content inventory). See its README.

## Conventions
- Dates `YYYY-MM-DD`; language codes `fa`, `en`, `ar`, `de`.
- CSV: UTF-8, comma-separated, header row required (see `templates/`).
- Never commit credentials, DB dumps or media.

## License
[MIT](LICENSE)

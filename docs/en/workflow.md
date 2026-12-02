[English](../en/workflow.md) · [فارسی](../fa/workflow.md) · [العربية](../ar/workflow.md)

# Workflow and conventions

## Every session
1. Read `NEXT-STEPS.md` (what to do now), `05-goals/GOALS.md` and the latest entry in `12-changelog/CHANGELOG.md`.
2. Work: audit, research, write or fix.
3. Update the matching files (keywords, content, links, rankings, audits).
4. Append an entry to `12-changelog/CHANGELOG.md`: what changed, why, expected effect.
5. Rewrite `NEXT-STEPS.md` with the prioritized tasks for the next session. Never end a session without it.
6. `git add -A && git commit && git push`.

`NEXT-STEPS.md` has the sections Now (highest priority), Soon, Waiting on / blocked, and Ideas / backlog.

## Conventions
- Dates: `YYYY-MM-DD`. Language codes: `fa`, `en`, `de`.
- CSV files: UTF-8, comma-separated, header row required (see [Templates](templates.md)).
- Never commit credentials, DB dumps or media. Secrets stay on the server or in a password manager.

## Rules for AI sessions (from `CLAUDE.md`)
- The repo is an SEO knowledge base for ONE website. Read `NEXT-STEPS.md`, `README.md`, `05-goals/GOALS.md` and the latest changelog entry first.
- Prefer data stored here over re-auditing the site, server or GSC; go live only for new data.
- After every session: update the relevant CSV/MD files, add a changelog entry, rewrite `NEXT-STEPS.md`, commit and push.
- Media: keep used/optimized files in `13-media/library/` (git-ignored) and the map in `13-media/MEDIA-MAP.csv`; look images up there instead of re-analyzing them. Do not re-transfer files already marked `uploaded` in `13-media/local-files.csv`.
- Never commit secrets, DB dumps or media (see `.gitignore`). Connection details live in `01-site-docs/CONNECT.md`.
- Never invent keyword volume or difficulty; leave blank until measured.
- Ask before changing the live site (publishing, redirects, plugin updates).
- If the folder structure changes, update the READMEs here and in the template repo it came from.

---
[← Back to index](index.md)

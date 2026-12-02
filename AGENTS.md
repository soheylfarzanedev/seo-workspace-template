# AGENTS.md

Instructions for AI coding agents (Codex, Cursor, Claude Code, etc.). Same rules as `CLAUDE.md`; this file exists so tools that look for `AGENTS.md` find them.

This repo is a persistent SEO knowledge base for ONE website. Start every session by reading `NEXT-STEPS.md`, `README.md`, `05-goals/GOALS.md` and the newest entry in `12-changelog/CHANGELOG.md`.

## Session loop
1. Read the files above. Use stored data first; go live (site, server, GSC) only for NEW data.
2. Do the work (audit, research, write, fix).
3. Update the matching CSV/MD files (`06-keywords/`, `08-content/`, `09-links/`, `10-rankings/`, `11-audits/`).
4. Add a dated entry to `12-changelog/CHANGELOG.md`: what changed, why, expected effect, how to measure.
5. Rewrite `NEXT-STEPS.md` with the prioritized to-do list for next time.
6. Commit (and push if asked).

## Rules
- Never commit secrets, DB dumps or media (see `.gitignore`). Connection details live in `01-site-docs/CONNECT.md`, without credentials.
- Never invent keyword volume or difficulty; leave blank until measured by a real tool.
- Ask before changing the live site (publishing, redirects, plugin updates).
- CSV files: UTF-8, comma-separated, header row required. Dates `YYYY-MM-DD`. Language codes `en`, `fa`, `ar`, `de`.
- If the folder structure changes, update the folder READMEs and the pages in `docs/en`, `docs/fa`, `docs/ar`.

See `examples/demo-site/` for a filled-in example and `docs/en/index.md` for the full documentation.

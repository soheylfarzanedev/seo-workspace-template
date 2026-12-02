# Project rules (for Claude / AI sessions)
This repo is an SEO knowledge base for ONE website. Read `NEXT-STEPS.md`, `README.md`, `05-goals/GOALS.md` and the latest `12-changelog/CHANGELOG.md` first.
- Prefer data stored here over re-auditing the site/server/GSC; go live only for NEW data.
- After every work session: update the relevant CSV/MD files, add a CHANGELOG entry, **rewrite `NEXT-STEPS.md` with the prioritized to-do list for next time**, commit and push.
- Media: keep used/optimized files in `13-media/library/` (git-ignored) and the library map in `13-media/MEDIA-MAP.csv`; look images up there instead of re-analyzing them. Don't re-transfer files already marked `uploaded` in `13-media/local-files.csv`.
- Never commit secrets, DB dumps or media (see `.gitignore`). Connection details: `01-site-docs/CONNECT.md`.
- Never invent keyword volume/difficulty; leave blank until measured.
- Ask before changing the live site (publishing, redirects, plugin updates).
- If the folder structure changes, update the READMEs here and in the template repo it came from.
- Docs live in three languages (`docs/en`, `docs/fa`, `docs/ar`) with identical filenames; update all three when a folder's purpose changes.
- `AGENTS.md` mirrors these rules for other AI tools; keep both in sync.
- `examples/demo-site/` is fake demo data: never put real client data there.

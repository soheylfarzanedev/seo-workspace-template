# How to connect / روش اتصال
No secrets here — keep credentials in `~/.ssh/config`, server env files, or a password manager.
- **SSH alias:** `ssh brewandbean-example` (host/user/key in `~/.ssh/config`)
- **Site path:** `/var/www/brewandbean.example/public` (placeholder)
- **WP-CLI:** `wpb() { ssh brewandbean-example "cd /var/www/brewandbean.example/public && wp $*"; }` (function, not a variable, so it works in zsh)
- **Google Search Console property:** `sc-domain:brewandbean.example`
- **Other tools:** Google Analytics (example), a rank tracker (name TBD), a backlink tool (name TBD)

# Fab Rides website

Static site for [fab-rides.co.uk](https://fab-rides.co.uk), published by Cloudflare Pages.

- Content: `tools/build.py` → run `python3 tools/build.py` → output in `site/`
- Italian version: `tools/pages_it.py` (main pages) and `tools/places_it.py` (place pages) → `site/*-it.html`. English is the main version; when an English page changes, update its Italian twin too. The build stops if a page has no twin.
- Style: `site/assets/site.css`
- Health check: `python3 tools/check.py`
- Rules for Claude: `CLAUDE.md`

**Cloudflare Pages settings:** framework preset *None*, build command *(empty)*, build output directory `site`.

# talorim.com website code

A version-controlled copy of the talorim.com website as it lives in ERPNext.
ERPNext stays the source of truth: edit pages there. Every night a GitHub Action
exports the site into this repository and commits whatever changed, so you can
see who changed what and when, and copy back any earlier version if an edit breaks a page.

## Layout
- `pages/<route>/` – one folder per Web Page (English at the root, Georgian under `ka/`):
  `content.html`, `style.css`, `script.js`, `context_script.py`, `meta.json`
- `blog/<route>/` – Blog Posts
- `themes/` – Website Theme (colours, fonts, SCSS)
- `web-forms/` – Web Forms
- `settings/` – Website Settings (header, footer, head HTML, robots.txt), Website Script, Contact Us, Portal, Blog settings

## Setup (once)
1. In ERPNext, create an API key and secret for a user that can **read** Web Page, Blog Post,
   Website Theme, Web Form and the website settings (read-only is enough).
2. In this repository: Settings → Secrets and variables → Actions → add `FRAPPE_API_KEY` and `FRAPPE_API_SECRET`.
3. Actions → "Nightly snapshot of talorim.com" → Run workflow, to take the first snapshot.

## Restoring a page
Open the file's history on GitHub, copy the version you want, and paste it into the
matching field of the Web Page in ERPNext.

# Stylos — revision 18 (preview)

**This is a preview build, not the live site.** The live site is
<https://www.stylos.uk/> and is served from a different repository; nothing here is
deployed to it.

What this build is: revision 17 — byte for byte what stylos.uk serves — with the promo
recordings carried onto it. Four projects show a recording in place of a screenshot: the
row plays the short cut of the plate in hand or under the pointer, and the case study
opens on the long one. It also fixes the desktop reveals, which on stylos.uk finish
before a room scrolls into view.

**It does not read Firestore.** `FB_ENABLED` in `js/firebase.js` is `false`, so the page
runs on the copy baked into `js/app.js`. stylos.uk reads the same database, so leaving the
read on would have meant either publishing (which changes stylos.uk) or watching the
database overwrite the row. The Console still edits, applies and exports; Publish reports
no project, deliberately.

The reasoning for every change is in `CHANGES.md`.

---

# Stylos production site

This folder is a deployment-ready static website. Serve its root over HTTPS so that `index.html`, `favicon.ico`, `site.webmanifest`, `robots.txt`, `sitemap.xml`, and `llms.txt` are available at the site root. The live address is `https://www.stylos.uk/` (GitHub Pages; `stylos.uk` redirects to it).

Revision 18 (2026-12-17): revision 17 with the promo recordings carried onto it, the desktop reveals fixed and the row's previews waking on hover. What changed from `../refactored-17/`, and why, is in `CHANGES.md`. This split build is the canonical code line; `stylos_15.html` is frozen as the last single-file revision.

**It does not read Firestore.** `FB_ENABLED` in `js/firebase.js` is `false`, so the page runs on the copy in `js/app.js` and the Console's Publish cannot write. stylos.uk reads the same database; see `docs/HANDOFF-2026-12-17.md` before turning it on.

## Structure

- `index.html` contains semantic markup, metadata, Open Graph tags, and static JSON-LD.
- `css/styles.css` contains the complete visual system.
- `js/` separates critical theme setup, Firebase reading, geometry, rendering, application behaviour, and `images.js` — the list of project images the Console's picker offers.
- `assets/images/projects/` contains the project screenshots as AVIF and WebP at several widths.
- `assets/videos/` contains the promo recordings: a short row cut (800 × 550) and a case cut for each of four projects, each with its frame-0 poster as WebP — sixteen files, 7.8 MB.
- `assets/og/stylos-og.jpg` is the 1200 × 630 link-preview image.
- `assets/icons/` contains the favicon set: `favicon.svg` (green) with `favicon-blue.svg` and `favicon-wax.svg` for the other inks, `apple-touch-icon.png` (180, full bleed), `icon-192.png` and `icon-512.png` for the manifest. `favicon.ico` (16/32/48) sits at the root.
- `tools/add-image.py` adds a project image (AVIF + WebP + the line in `js/images.js`); `tools/og-image.html` re-renders the preview image. Neither is loaded by the site.
- `CHANGES.md` records revision 18 and the reasoning behind each value, with the recording work of 26–27 November as its appendix. Revision 17's is in `../refactored-17/CHANGES.md`.
- `SECURITY-AUDIT.md` records resolved and deployment-level security work.
- `QA-REPORT.md` records the verification of the refactor (22 September), of revision 17 and of revision 18.

## Deployment checks

1. Publish the folder at `https://www.stylos.uk/` with HTTPS enabled. `CHANGES.md`, `README.md`, `QA-REPORT.md` and `SECURITY-AUDIT.md` are notes, not pages: leave them out of the published repository if they should not be public.
2. After the deploy, paste `https://www.stylos.uk/` into Facebook's Sharing Debugger and press **Scrape Again**, so the new preview replaces the cached one.
3. Configure the response headers listed in `SECURITY-AUDIT.md`.
4. Confirm the Firebase API-key allowlist, App Check, Authentication users, and Firestore rules.
5. Submit `https://www.stylos.uk/sitemap.xml` in Google Search Console and inspect the rendered URL.
6. Test the deployed page in Google Rich Results Test and PageSpeed Insights.
7. Confirm that the production host does not block Googlebot or OAI-SearchBot.

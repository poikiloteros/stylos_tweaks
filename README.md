# Stylos — revision 19

**This repository is the live site.** <https://www.stylos.uk/> is served from here —
GitHub Pages, branch `main`, the root — and the `CNAME` file in the root names
`www.stylos.uk`; the apex, `stylos.uk`, redirects to it. Until 17 December 2026 the
domain was served from a different repository, `poikiloteros/stylos`, which still holds
revision 17 and no longer answers at it. Keep `CNAME` when syncing this folder from
`refactored-N/`: the sync recipe deletes whatever it does not know, and a repository
without the file stops serving the domain.

What this build is: revision 17 with the promo recordings carried onto it, the desktop
reveals fixed (on 17 they finished before a room scrolled into view), the row's previews
waking when pointed at, and *Load snapshot* in the Console.

**It runs on its own Firestore collections** — `rooms_19`, `site_19`, `works_19`, in the
same project 17 used. 17 read `rooms`, `site` and `works`, which nothing here reads or
writes. So the Console here publishes for real: what it writes is what stylos.uk shows
within a second. While the collections are empty the page runs on the copy in `js/app.js`.

The reasoning for every change is in `CHANGES.md`.

---

# Stylos production site

This folder is a deployment-ready static website. Serve its root over HTTPS so that `index.html`, `favicon.ico`, `site.webmanifest`, `robots.txt`, `sitemap.xml`, and `llms.txt` are available at the site root. The live address is `https://www.stylos.uk/` (GitHub Pages; `stylos.uk` redirects to it).

Revision 19 (2026-12-17): revision 18 — 17 with the promo recordings, the desktop reveals fixed, previews on hover — on its own Firestore collections, with *Load snapshot* in the Console and the Aphrodisias cuts starting on their best frame. What changed from `../refactored-18/`, and why, is in `CHANGES.md`; 18's own reasons are in `../refactored-18/CHANGES.md`. This split build is the canonical code line; `stylos_15.html` is frozen as the last single-file revision.

**It reads its own collections:** `rooms_19`, `site_19` and `works_19` in the project stylos.uk uses (`FB_SET` in `js/firebase.js`). Revision 17, in the old repository, reads `rooms`, `site` and `works`; nothing in this build reads or writes those. While the set is empty the page runs on the copy in `js/app.js`.

## Structure

- `index.html` contains semantic markup, metadata, Open Graph tags, and static JSON-LD.
- `css/styles.css` contains the complete visual system.
- `js/` separates critical theme setup, Firebase reading, geometry, rendering, application behaviour, and `images.js` — the list of project images the Console's picker offers.
- `assets/images/projects/` contains the project screenshots as AVIF and WebP at several widths.
- `assets/videos/` contains the promo recordings: a short row cut (800 × 550) and a case cut for each of four projects, each with its frame-0 poster as WebP — sixteen files, 7.8 MB.
- `assets/og/stylos-og.jpg` is the 1200 × 630 link-preview image.
- `assets/icons/` contains the favicon set: `favicon.svg` (green) with `favicon-blue.svg` and `favicon-wax.svg` for the other inks, `apple-touch-icon.png` (180, full bleed), `icon-192.png` and `icon-512.png` for the manifest. `favicon.ico` (16/32/48) sits at the root.
- `tools/add-image.py` adds a project image (AVIF + WebP + the line in `js/images.js`); `tools/og-image.html` re-renders the preview image; `tools/rotate-loop.py` makes a looping cut start on the frame its poster shows. None is loaded by the site.
- `CHANGES.md` records revision 19 and the reasoning behind each value. Revision 18's, with the recording work of 26–27 November as its appendix, is in `../refactored-18/CHANGES.md`.
- `SECURITY-AUDIT.md` records resolved and deployment-level security work.
- `QA-REPORT.md` records the verification of the refactor (22 September) and of revisions 17, 18 and 19.

## Deployment checks

1. Publish the folder at `https://www.stylos.uk/` with HTTPS enabled. `CHANGES.md`, `README.md`, `QA-REPORT.md` and `SECURITY-AUDIT.md` are notes, not pages: leave them out of the published repository if they should not be public.
2. After the deploy, paste `https://www.stylos.uk/` into Facebook's Sharing Debugger and press **Scrape Again**, so the new preview replaces the cached one.
3. Configure the response headers listed in `SECURITY-AUDIT.md`.
4. Confirm the Firebase API-key allowlist, App Check, Authentication users, and Firestore rules. The rules must list the `_19` collections — `firebase content/rules/firestore.rules` is the deployed copy.
5. Submit `https://www.stylos.uk/sitemap.xml` in Google Search Console and inspect the rendered URL.
6. Test the deployed page in Google Rich Results Test and PageSpeed Insights.
7. Confirm that the production host does not block Googlebot or OAI-SearchBot.

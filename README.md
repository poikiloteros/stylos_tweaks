# Stylos — gallery tweaks (preview)

**This is a preview build, not the live site.** The live site is
<https://www.stylos.uk/> and is served from a different repository; nothing here is
deployed to it.

What this build shows: the four promo recordings in place of the project screenshots —
3DAph, Festivals & Society, EREN and Portrait painter — with the row playing the short
cut while a card is in hand, and the case study opening on the long one.

Two things to know before reading the code:

1. **It does not read Firestore.** `FB_ENABLED` in `js/firebase.js` is `false`, so the
   page runs on the copy baked into `js/app.js`. The live site reads the same database
   this build would, so leaving the read on would have meant either publishing (which
   changes stylos.uk) or watching the database overwrite the row. The Console still
   edits, applies and exports; Publish reports no project, deliberately.
2. **It is two revisions behind the live site.** This was built from
   `refactoring/production/`, which predates revisions 16 and 17. The recordings have to
   be forward-ported onto revision 17 before they can ship. `CHANGES.md` §12 has the
   detail.

The reasoning for every change is in `CHANGES.md`.

---

# Stylos production site

This folder is a deployment-ready static website. Serve its root over HTTPS so that `index.html`, `robots.txt`, `sitemap.xml`, and `llms.txt` are available at the site root.

## Structure

- `index.html` contains semantic markup, metadata, and static JSON-LD.
- `css/styles.css` contains the complete visual system.
- `js/` separates critical theme setup, Firebase reading, geometry, rendering, and application behaviour.
- `assets/` contains the local project screenshots and favicon.
- `SECURITY-AUDIT.md` records resolved and deployment-level security work.
- `QA-REPORT.md` records source-preservation and browser-verification results.

## Deployment checks

1. Publish the folder at `https://www.stylos.uk/` with HTTPS enabled.
2. Configure the response headers listed in `SECURITY-AUDIT.md`.
3. Confirm the Firebase API-key allowlist, App Check, Authentication users, and Firestore rules.
4. Submit `https://www.stylos.uk/sitemap.xml` in Google Search Console and inspect the rendered URL.
5. Test the deployed page in Google Rich Results Test and PageSpeed Insights.
6. Confirm that the production host does not block Googlebot or OAI-SearchBot.

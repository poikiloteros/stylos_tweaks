# Quality assurance report

Test date: 22 September 2026

## Source preservation

- The supplied `index.html` was read but not modified.
- Source `index.html` SHA-256: `622882f3b65b8199062ac2f3495f3b4c7705cf4b41d1ba4d000f86e5fb4dc4c3`
- Every supplied project screenshot was copied byte-for-byte. Binary comparisons passed for all five mappings.

## Static validation

- All six JavaScript files pass `node --check`.
- `sitemap.xml` passes `xmllint --noout`.
- No HTML, CSS, or JavaScript source comments remain.
- The five former Cloudinary project-image URLs no longer occur in production code.
- The Firebase project configuration and pinned SDK version are preserved.
- The production tree contains no `.DS_Store` file.

## Browser verification

- Desktop: 1440 × 900.
- Tablet: 768 × 1024.
- Mobile: 390 × 844.
- All thirteen sections render and retain their routing addresses.
- Six project cards render in the live Firestore order.
- All five local screenshots load successfully at their original pixel dimensions.
- The landing animation, palette controls, compact navigation, project case-study overlay, responsive project stack, portrait treatment, and authenticated editing-console gate were exercised.
- The editing console rendered all 23 Firestore-backed documents during a successful live read.
- The local fallback path was also observed and rendered successfully when the backend did not answer inside its existing 2.2-second ceiling.
- No Content Security Policy violation was reported during a clean load.

## Known intentional runtime messages

The page reports when a room is taller than a viewport and relaxes scroll snapping for that room. These warnings are part of the existing responsive behaviour and were observed at desktop, tablet, and mobile sizes.

---

# Revision 17 — 25 September 2026

## Static validation

- All seven JavaScript files pass `node --check`; `tools/add-image.py` compiles.
- `sitemap.xml` passes `xmllint --noout`; the static JSON-LD parses; `site.webmanifest` parses.
- No HTML, CSS, or JavaScript source comments were added.
- No element id is used twice in `index.html`.
- No served file names `stylos.co` or `office@` any more.
- The production tree contains no `.DS_Store` file and no test harness (`probe.html`, `js/probe.js`, `vt-test.html` and `js/vt-test.js` were made for verification and deleted).

## Browser verification

- Desktop 1440 × 900 and phone 375 × 812 (3×), in a visible headless Chrome driven with real mouse input: all thirteen rooms answer, `dist` finite, no console errors, no failed requests, no Content Security Policy violations, copy read live from Firestore.
- The introduction's beats on a synthetic clock; the returning-visit and reduced-motion paths.
- The showroom settle, the ink reveal, the card-to-case morph and its return, the drawn email line, the copy control (clipboard read back), the sliding nav rule, the favicon per ink.
- The Console: the new work fields, the image picker, the Link tool, adding a project with the new image, Apply and Revert. Publish was not pressed.

## Not verified

- Real hardware, Safari, Firefox, and the Facebook preview itself (only after deployment).

---

# Revision 18 — 17 December 2026

## Static validation

- All seven JavaScript files pass `node --check`.
- No HTML, CSS, or JavaScript source comments were added.
- The production tree contains no `.DS_Store` file and no test harness; the drivers used for verification lived outside the folder.
- `js/firebase.js` has `FB_ENABLED = false`; nothing in the build writes to or reads from Firestore.

## Browser verification

- Desktop 1440 × 900 and phone 375 × 812, in headless Chrome driven in real time with real wheel and pointer input, beside stylos.uk in the same browser: all thirteen rooms walked, `dist` finite, the same overflowing rooms by the same amounts (works excepted: six plates at 16:11), no console errors, no failed requests, no response over 400, no CSP violation.
- The copy diffed field by field against a live read of stylos.uk.
- Every case study opened; the live links on Aphrodisias and Festivals & Society and the profile link in About render as on stylos.uk.
- The card-to-case morph frozen mid-flight on a recording plate.
- The row's previews: on arrival, on hover, handing over between cards, on leaving the row, on a phone, under reduced motion.
- The reveals on scroll, measured against stylos.uk (`CHANGES.md` §2).
- The Console's media fields on a work. Apply and Publish were not pressed.

## Not verified

- Real hardware, Safari, Firefox, a touch-screen laptop.

---

# Revision 19 — 17 December 2026

## Static validation

- All seven JavaScript files pass `node --check`; `tools/rotate-loop.py` runs; `sitemap.xml` passes `xmllint --noout`.
- No HTML, CSS, or JavaScript source comments were added.
- The production tree contains no `.DS_Store` file and no test harness.
- `js/firebase.js`: `FB_ENABLED = true`, `FB_SET = '19'`. Every collection the read and the Console's Publish touch goes through `FB_COL`.

## Backend

- Firestore rules redeployed with the `_19` collections added to both lists, nothing else changed; reads checked from outside before and after (`site` 200, `site_19` 200, an unlisted collection 403).
- stylos.uk's copy read before and after the deploy: identical.

## Browser verification

- 1440 × 900 and 375 × 812 in headless Chrome, real time: all thirteen rooms, every case study, the same results as revision 18, no console errors.
- The row plates at rest on their posters, waking on `playing`, resting back to the poster; the case masthead's poster under its video.
- Load snapshot: refusal of a malformed file, the live snapshot loaded, applied and reverted, an Export round-trip.

## Not verified

- Publish (needs the account's sign-in), sign-in from `poikiloteros.github.io`, real hardware, Safari, Firefox.

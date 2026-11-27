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

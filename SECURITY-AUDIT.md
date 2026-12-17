# Security audit

Audit date: 22 September 2026 · updated for revision 17, 25 September 2026, and revisions 18 and 19, 17 December 2026

## Revision 19

- The build reads and writes `rooms_19`, `site_19` and `works_19` (`FB_SET` in `js/firebase.js`). The Firestore rules were redeployed with those three names added to the existing read and write lists and nothing else changed; the deployed file is `firebase content/rules/firestore.rules`. The live collections' access is unchanged.
- **Open, and older than this revision:** the write rule is `request.auth != null` — any signed-in account. Firebase's Email/Password provider lets anyone create an account from the public API key unless sign-up is switched off (Authentication → Settings → User actions → *Enable create (sign-up)*). If it is on, a stranger can make an account and publish. Turn sign-up off, or tie the rule to the one account's UID. Not changed here: it is a decision about the account, and it applies to the live collections as much as to the new ones.
- *Load snapshot* reads a local file into the panel only; nothing it loads reaches the page before Apply or Firestore before Publish, and every address in it still passes the same allow-list and escaping when rendered.

## Revision 18

- Video arrives: `media-src 'self' https://res.cloudinary.com` is added to the meta policy and to the header below. Without it a `<video>` falls through to `default-src 'self'`, so a Cloudinary-hosted MP4 published from the Console would fail silently while every local file worked.
- Every media field (`video`, `videoPoster`, `caseVideo`, `casePoster`) passes the same allow-list and escaping as `img` before it reaches an attribute, in the row and in the case masthead.
- `FB_ENABLED` in `js/firebase.js` was `false` in revision 18: the build read nothing from Firestore and could not publish to it. Revision 19 turns it on against its own collections.

## Revision 17

- Rich text may now carry links (`{link|label|address}`, `{b|label|address}`, or a bare `https://` address). Every address passes the same allow-list as the footer's hrefs (`https://`, `http://`, `mailto:`, `#`, a root-relative or `./` path) and is escaped once; anything else is printed as text. External links open in a new tab with `rel="noopener"`.
- Project image fields are resolved against `js/images.js`; an address not in it is rendered only after the same allow-list and escaping as before, now also in the case-study masthead, where it had been inserted unescaped.
- The canonical domain is `www.stylos.uk`. `stylos.co`, which the files named until 16, belongs to someone else and cannot receive mail; nothing points at it now.
- No new origin is loaded, so the Content Security Policy is unchanged.

## Resolved in this refactor

- The source was split into external CSS and JavaScript files, removing accumulated source comments without changing the runtime layers or their order.
- Portfolio screenshots now load from same-origin local assets. Firestore-supplied project image URLs are overridden by the approved local asset map after content is read. *(Revision 17: the slug-keyed map is replaced by the image list in `js/images.js`. An image field that names a listed image renders the local files; any other address is still confined by the CSP's `img-src` to this site and Cloudinary, and a Firestore write still needs the signed-in owner.)*
- A restrictive Content Security Policy is present in `index.html`. It allows the local site, the pinned Firebase SDK host, Google Fonts, the existing Cloudinary tablet/stylus/portrait imagery, and the Firebase endpoints required by the current application.
- The Firebase SDK remains pinned to version 10.14.1.
- Backend-derived text is escaped before HTML insertion; rich-text tokens remain closed and link/image destinations remain allow-listed.
- Relative same-origin asset paths are now accepted by the URL allow-list without permitting active schemes such as `javascript:`.
- The editing-console email and password inputs now declare the correct autocomplete purposes.
- No private key, service-account JSON, password, OAuth secret, bearer token, or private Firebase credential was found in the source.

## Firebase browser configuration

The Firebase browser API key and project identifiers remain in `js/firebase.js` because the live client requires them. Firebase documents this configuration as public project identification, not authorization. Do not attempt to conceal it in another client-side file or environment variable; anything delivered to a browser remains public.

## Must be verified in Firebase and Google Cloud

These controls cannot be established from static source code and were not changed remotely:

1. Restrict the browser key to the Firebase-related APIs actually used. Do not allow the Generative Language API or unrelated Google APIs on this key.
2. Add HTTP referrer restrictions for `https://www.stylos.uk/*` and `https://stylos.uk/*`, plus only the preview domains genuinely required for deployment testing (`http://localhost/*` and `http://127.0.0.1/*` for local work).
3. Enable Firebase App Check for Cloud Firestore after testing it in monitor mode.
4. Verify that Email/Password Authentication contains only the intended studio owner account.
5. Replace a broad `request.auth != null` write rule with an explicit owner UID check. Public reads should be limited to the three content collections; all other paths should deny access.

A suitable rules shape is:

    rules_version = '2';
    service cloud.firestore {
      match /databases/{database}/documents {
        function isOwner() {
          return request.auth != null && request.auth.uid == 'REPLACE_WITH_OWNER_UID';
        }

        match /rooms/{document} {
          allow read: if true;
          allow write: if isOwner();
        }

        match /works/{document} {
          allow read: if true;
          allow write: if isOwner();
        }

        match /site/{document} {
          allow read: if true;
          allow write: if isOwner();
        }

        match /{document=**} {
          allow read, write: if false;
        }
      }
    }

Test the rules in the Firebase Rules Playground and emulator before publishing. The placeholder UID must never be deployed unchanged.

## Hosting headers still required

The page-level CSP provides a useful baseline, but the host should also send these HTTP response headers:

    Content-Security-Policy: default-src 'self'; script-src 'self' https://www.gstatic.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob: https://res.cloudinary.com; media-src 'self' https://res.cloudinary.com; connect-src 'self' https://*.googleapis.com https://*.firebaseio.com https://*.firebaseapp.com https://www.gstatic.com; object-src 'none'; base-uri 'self'; form-action 'self' mailto:; frame-src 'none'; frame-ancestors 'none'; upgrade-insecure-requests
    Referrer-Policy: strict-origin-when-cross-origin
    X-Content-Type-Options: nosniff
    X-Frame-Options: DENY
    Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
    Strict-Transport-Security: max-age=31536000; includeSubDomains

Set these in the actual hosting platform. Meta tags cannot provide HSTS, clickjacking protection, MIME sniffing protection, or a permissions policy.

## Content items to confirm before launch

- Several case-study paragraphs are explicitly marked `PLACEHOLDER` in the live content. They were preserved because this refactor was required not to change content.
- The Are.na and ORCID footer links still point to `#`.
- Confirm that the Garford Street address in the footer, which the JSON-LD now also gives, and the stated commission availability are intended for public indexing.
- The production origin is `https://www.stylos.uk/`; canonical, Open Graph, sitemap, and crawler files use it.

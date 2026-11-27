# Security audit

Audit date: 22 September 2026

## Resolved in this refactor

- The source was split into external CSS and JavaScript files, removing accumulated source comments without changing the runtime layers or their order.
- Portfolio screenshots now load from same-origin local assets. Firestore-supplied project image URLs are overridden by the approved local asset map after content is read.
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
2. Add HTTP referrer restrictions for `https://www.stylos.uk/*`, plus only the preview domains genuinely required for deployment testing.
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
- Confirm that the Beaumont Street address and the stated commission availability are intended for public indexing.
- Confirm that `https://www.stylos.uk/` is the final production origin before deployment; canonical, Open Graph, sitemap, and crawler files use it.

# Revision 19 — 2026-12-17

Built from `../refactored-18/`, which is untouched beside it. The production files stay
free of comments, as the refactor's QA contract requires; the reasoning that would have
been a comment — why a number is what it is, what the old one got wrong, the one knob to
reach for — is here. Revision 18's reasoning, and the recording work's in its appendix,
is in `../refactored-18/CHANGES.md` and still describes most of this code.

**What was asked:** push 18 to the preview; give this version its own collections in
Firestore, as proposed in `docs/HANDOFF-2026-12-17.md` §5; give Aphrodisias a better
preview still, by adding the still seamlessly or editing the video minimally, whichever
is better; add the *Load snapshot* button to the Console. In a word: make it ready to
launch at stylos.uk in place of 17 — but let Arkadiy check how it runs live, on its own
backend, first.

**Nothing at stylos.uk changed**, and its copy is exactly what it was: read before and
after, field by field, identical. The one change to the backend it shares is additive
(§1).

---

## 1 · Its own collections

**This revision reads and writes `rooms_19`, `site_19` and `works_19`.** Revision 17, on
stylos.uk, reads `rooms`, `site` and `works`, and nothing here touches them. So the
copy for the new site can be written, read, corrected and written again — from the
preview, which is the same code — while the live site goes on reading what it always
has. The switch is a deploy, and the way back is reverting that deploy: 17 returns and
reads collections nobody has written to since 25 September.

**The code.** `js/firebase.js` names the set once:

```js
const FB_ENABLED = true;
const FB_SET = '19';
const FB_COL = name => FB_SET ? name + '_' + FB_SET : name;
```

and hands `FB_COL` to the page as `window.__FB.col`. The read uses it; so does the
Console's Publish, for every `setDoc`, for the read of `works` that decides what to
delete, and for every `deleteDoc` — so Publish can no longer reach the live collections
from this build at all. The Console's source line says *Live · Firestore · set 19*,
Publish says which three collections it wrote, and Export names its file
`stylos-copy-19-<date>.json`.

**`FB_SET` names a copy, not a revision.** Revision 20 should keep reading `_19` unless
it needs copy that 19 cannot show; a new set is for the day the shape of the copy and
the live site's code have to part again. `''` points a build back at the unsuffixed
collections.

**The read is on.** `FB_ENABLED` is `true` again. With the set empty the page runs on its
seed, exactly as with the read off — `applyRemote` replaces only what the database
returns, and an empty collection returns nothing — so turning the read on changed
nothing that can be seen until something is published.

**The rules, deployed from `firebase content/rules/` with the Firebase CLI:**

```
match /{col}/{doc} {
  allow read:  if col in ['rooms', 'works', 'site', 'rooms_19', 'works_19', 'site_19'];
  allow write: if request.auth != null
               && col in ['rooms', 'works', 'site', 'rooms_19', 'works_19', 'site_19'];
}
```

The same two rules as before, word for word, with three more names in each list — the
rule recorded in `firebase content/00-README.md` and exercised in A6, and what the live
rules were measured to do: `site` readable, `rooms_18` refused. Checked after the deploy
from outside, with the page's own key: `site` 200, `site_19` and `works_19` 200 and
empty, an unlisted collection still 403. The Firebase console keeps the previous rules
in its history, so they are one click from restored.

**Why collections and not a second database.** Firestore can hold more than one database
in a project, each with its own rules, which would have left the live rules untouched.
It was not taken: the free quota covers only the default database, so a second one
means billing on the project, and collections were what was asked for. Worth keeping in
mind if the project ever moves to a paid plan.

**What is in the set now: nothing.** Writing to it needs the signed-in account, which is
Arkadiy's. The first Publish from the preview's Console fills it with this revision's
copy; *Load snapshot* (§2) can fill it from any earlier Export instead.

---

## 2 · Load snapshot

A button beside Export. It reads a JSON file from the computer into the panel — the
whole copy tree, every room, every site document, every work in the row — and changes
nothing else: not the page until **Apply**, not Firestore until **Publish**, and
**Revert** puts back what the panel opened with. It is what makes Export a backup: a
file Export wrote can now be put back from the page itself, with no service-account key
and no script.

**What it reads.** A file made by Export (`{ generated, note, collections: { rooms,
site, works } }`), or one shaped like the seeding script's
(`{ rooms, site, works }`), which is how `firebase content/stylos-firestore-LIVE-2026-12-17.json`
is written. Works keyed by document id are put in their `order`; a list is taken as it
stands. `id` and `order` are dropped on the way in, since Publish writes both from the
row's own order.

**The file is the whole truth.** Nothing is merged with the page's own copy, and the
local recordings are not filled in by slug the way a read from Firestore fills them: a
snapshot taken before a project had a video loads without one. A restore that quietly
added fields would not be a restore.

**What it refuses**, saying why: a file that is not JSON, one without room, site or work
documents, one whose documents are not objects. If the panel holds edits that have not
been applied, it asks before replacing them.

---

## 3 · The rest frame — Aphrodisias, and every plate

**Aphrodisias was the visible half of a wider fault.** The row plate rests on its
poster, plays from frame 0, and in 18 was wound back to frame 0 and shown again when it
went to rest. That holds together only when the poster *is* frame 0, and it was true for
two of the four recordings. Measured, poster against the cut's own first frame, mean
difference per channel:

| cut | row | case |
|---|---|---|
| Festivals & Society | 1.30 | 4.78 |
| Portrait painter | 1.45 | 1.07 |
| **Aphrodisias** | **— poster 112, frame 0 the empty landing** | **— poster 322, frame 0 the empty landing** |
| **EREN** | **19.62** | **17.42** |

The 3DAph cuts were made with their posters deliberately elsewhere — the README beside
them says the carousel rests on the inscription with its dossier and the case on the
closing view along the proskenion — while their frame 0 is the landing page before it
has drawn anything: a dark band with a title. So the plate rested on a grey interface
view, cut to a dark band the moment it was pointed at, and after one play rested on the
dark band for good. EREN did the same with its logo intro.

**Two changes, one for each half.**

**1. The 3DAph cuts now start on their best frame.** Both are true loops — their last
frame differs from their first by 0.33/255 and 0.02/255 — so a loop can be made to start
on any frame without a jump anywhere: the old join moves into the middle, where it was
already invisible. They start on the landing page fully drawn, the gate and the two
erotes, which is the strongest picture at plate size, the one stylos.uk has shown for
this project since September, and — row and case alike — the same picture, so the card
grows into the masthead as one image when a case opens.

- Row: **frame 30 of 147.** The landing is still from frame 29 to 34 (zero difference
  between consecutive frames) and lifts off at 35. Starting at 30 gives a sixth of a
  second of stillness before the motion, so the first frames decode inside a hold.
- Case: **frame 40 of 339.** Still from 38 to 47; the scroll to the models starts at 48.
  A quarter of a second, which is the time the morph takes to land.

The film keeps its order; only its opening build moves to the end of the loop. Both were
encoded from the lossless composed frames in
`promo videos/3DAph project videos/.work/frames/`, not re-encoded from the site files, with
the settings the site's other cuts use (CRF 27 and 28, keyframe every 60, BT.709,
fast-start, no audio). Row 418 KB (was 445), case 2.07 MB (was 1.97). The poster is
written from the same source frame. The originals in the promo folder are untouched.

`tools/rotate-loop.py` does this for any looping cut and refuses one that does not loop.

**2. A plate at rest now shows its poster, always** — before it has played and after.
The poster is a still beneath the video (18 already put it there for the dissolve); at
rest the video is invisible over it. Waking starts the video and shows it only on
`playing`, when its first frame is on screen, over **240 ms**; resting fades it out over
**440 ms** while it is still moving and winds it back out of sight, as in 18. Where the
poster is frame 0 — Festivals, the painter, and now Aphrodisias — both crossings are
invisible. Where it is not — EREN — the reader sees its atlas page blend into its logo
intro, rather than a cut, and the plate goes back to the atlas page when it rests rather
than staying on the logo. The case masthead does the same: its poster under the video
until the video plays, then 240 ms into motion.

**Why 240 in and 440 out.** Waking answers a gesture and should feel immediate; 240 ms
reads as the picture starting, not fading. Resting is the motion thinning away behind
the pointer, and 440 ms is the figure 18 settled on so that it finishes with the
returning grating. Under reduced motion both are instant.

**The knobs:** `SHOT_REST` and the two `opacity` durations on `.shot video` (240 ms) and
`.shot.resting video` (440 ms); `.case-media.waiting` for the masthead.

---

## 4 · Ready to launch

- `llms.txt` lists EREN, in the site's own words, between Festivals and the painter, as
  the row has it. No address: the copy does not give one.
- `sitemap.xml` is dated 2026-12-17.
- `stylos-launch/` beside the docs is a clone of the stylos.uk repository with this
  revision committed on a local branch, `revision-19`, on top of the live `main`: the
  site's files replaced, `CNAME` and the repository's own README and CHANGES kept,
  nothing pushed. Launching is pushing that branch to `main`; the way back is reverting
  that one commit. `docs/HANDOFF-2026-12-17.md` §9 has the commands.

---

## Verified

In headless Chrome driven in real time:

- **stylos.uk after the rules deploy:** its copy read and diffed against the read taken
  before — identical.
- **1440 × 900 and 375 × 812:** all thirteen rooms, `dist` finite and matching 18
  (studio 807.8 and 807.9, method 295.5 on both), the same overflow as 18, every case
  study opened with its links, no console errors. With the set empty, the page runs on
  its seed.
- **The plates:** every recording at rest on its poster before arrival; card one fading
  in once it plays; EREN pointed at fading in within 120 ms and, on leaving, back on its
  atlas page, paused at 0; card one taking over. The EREN case masthead shown 120 ms
  after it opens, all but fully in by 240.
- **The 3DAph cuts:** 147 and 339 frames, 800 × 550 and 1440 × 810, High, yuv420p,
  BT.709; the poster against the encoded frame 0 differs by compression grain alone
  (3.4 and 3.2, against 1.3–1.5 for the row posters of Festivals and the painter).
- **Load snapshot:** a file without documents refused with its reason; the live snapshot
  of 17 December loaded (9 rooms, 5 site documents, 5 works in their order), applied
  (five still plates, *About Stylos*), and reverted; an Export of this build round-trips
  to the same six works in the same order.
- **The rules:** compiled, dry-run, deployed; reads checked from outside before and
  after.

**Not verified:** Publish, which needs Arkadiy's sign-in; sign-in itself from
`poikiloteros.github.io`, which has never been tried — if Firebase refuses it, the fix is
to add that domain under Authentication → Settings → Authorised domains; real hardware,
Safari, Firefox.

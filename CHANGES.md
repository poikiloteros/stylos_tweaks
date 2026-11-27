# Gallery tweaks — 2026-11-26

Built from `refactoring/production/`, which is untouched beside it. The production files
stay free of comments, as the refactor's QA contract requires; the reasoning that would
have been a comment — why a number is what it is, what the old one got wrong, the one
knob to reach for — is here.

**What was asked:** put the promo recordings in place of the screenshots; check their
format, size and resolution and cut them down if they are heavy; use the case-study cut
in the case study and the shorter cut in the row; change the masking, which was too
heavy for moving footage, in both places; and let the back office set either a video or
a screenshot for a given project. Nothing was to be written to Firestore — the fields
are here, the values are Arkadiy's to publish.

Nothing else moved: no colour, no typeface, no room, no keyframe, no copy.

---

## 1 · The recordings, and what they were re-encoded to

All six arrived as silent, faststart H.264 MP4s, 30 fps, yuv420p, High profile. The
containers were already right — `moov` before `mdat` in every one, so each starts
playing before it has finished arriving — and no file carried an audio track. Nothing
about the *format* needed changing.

The **dimensions** were already matched to their places, and that is worth recording
because it is what makes the whole change cheap. Every carousel cut is **800 × 550**,
which is 16:11 — exactly the `.shot` plate's ratio, so the row needed no crop. The case
cuts are not of one ratio: Sofia and EREN are **1440 × 810** (16:9) and Festivals is
**1512 × 576** (21:8, the ratio the masthead already had). Section 3 is about that.

The **weight** did need changing. The three recordings were encoded at very different
rates — Festivals at 0.2 Mbps, Sofia at 1.8, EREN at 1.5 for the same 800 × 550 plate —
because a flat graphic page compresses to nothing and a photographic one does not. All
six were re-encoded at a constant quality rather than a constant rate, so each file
costs what its own content costs:

```
libx264 -profile:v high -pix_fmt yuv420p -preset slow -crf <q>
        -g 60 -keyint_min 30 -sc_threshold 0 -movflags +faststart -an
```

| file | was | now | cut |
| --- | --- | --- | --- |
| `sofia-sharomazova-carousel.mp4` · 3.8 s | 860 KB | **444 KB** | CRF 27 |
| `festivals-and-society-carousel.mp4` · 4.2 s | 106 KB | **56 KB** | CRF 27 |
| `eren-carousel.mp4` · 4.9 s | 934 KB | **561 KB** | CRF 27 |
| `sofia-sharomazova-case.mp4` · 7.4 s | 3030 KB | **1799 KB** | CRF 28 |
| `festivals-and-society-case.mp4` · 11.3 s | 881 KB | **528 KB** | CRF 28 |
| `eren-case.mp4` · 9.5 s | 3505 KB | **1760 KB** | CRF 28 |

**Why 27 and 28 and not something braver.** These are recordings of interfaces, and the
thing that fails first under compression is small type, not colour. The encodes were
measured against their sources with SSIM: the carousel cuts land between 0.983 and
0.999, the case cuts at 0.989 and 0.990. The worst single frame of the worst file — the
Sofia case study at frame 137, SSIM 0.967 — was pulled out of both the source and the
encode and put side by side: the 10 px monospace labels in the recording ("Watercolour
crayons", "Garford, UK") are identical. CRF 30 was tried and would have saved a further
330 KB a file at SSIM 0.985; it was not taken, because the margin bought by 28 is the
margin that keeps the recording readable rather than merely recognisable, and the case
file is fetched once, on demand, by a reader who has chosen to open the project.

**Why nothing was scaled down.** 800 px for a plate that is at most 410 CSS px wide is
exactly 2× — right for a retina screen and no more. 1440 px for a masthead that is at
most 1440 CSS px wide is 1×; on a phone the masthead is about 390 CSS px at a device
ratio of 3, which is 1170 — still under 1440. A separate small variant would have been
dead weight at both ends, and `<source media="…">` is not honoured on `<video>` in any
case, so it would have had to be chosen in script.

**Posters.** Festivals and EREN came with WebPs at their cuts' own dimensions; those are
carried across untouched. Sofia had none, so frame 0 of each cut was taken and written
with `cwebp -q 78 -m 6` — 16 KB and 31 KB. Frame 0 is the right frame and not an
arbitrary one: the carousel cuts are built to close back onto their opening, so the
poster *is* the loop's rest position and the first play begins without a jump.

Total for twelve files: **5.3 MB**, of which at most one carousel cut and one case cut
are ever in flight at a time.

---

## 2 · The row plate

**Was:** `<img>` with `object-fit: cover`, a `filter` of `saturate(.5) contrast(1.03)
brightness(.9)` that cleared on hover, and `.scan` — a one-pixel vertical grating every
four pixels at 0.9 opacity — laid over the top. The grating is what makes a screenshot
read as a specimen rather than as a picture, and over a still it is right.

**Now:** a project that carries a `video` gets a `<video muted loop playsinline
preload="none">` in the same box, with the poster as its rest frame, and the plate takes
the class `has-video`.

**The masking.** The grating survives, at **0.42** instead of 0.9, and only while the
plate is at rest; the moment the plate plays it goes to 0 over 480 ms, and the
desaturation goes with it. This is the answer to "too heavy, and not best fitting for a
video", and it is a narrower claim than removing the grating outright. A grating over
*moving* footage is wrong — it fights the motion and it reads as a fault in the file.
A grating over a *still frame* is the row's own way of saying a plate has not been
opened yet, and taking it off the video plates alone would have left two kinds of card
in one row with no relation between them. So the grating marks the unread plate, at
about half strength because a recording's first frame is a live interface rather than a
flat capture, and waking up is the gesture of shedding it. The rest filter was matched
to the stills' at `saturate(.52) brightness(.9)`, from a first attempt at
`saturate(.66) brightness(.93)` that was too close to the playing state to read as a
change at all.

**The stacked row is 16:11 too, which is a change to the still plates.** Below 900 px
`.shot` was `16 / 10`, against `16 / 11` everywhere else. A recording is 16:11 and must
not be cropped — a 16:10 box would have taken 50 px off the bottom of a 550 px frame,
which on these cuts is where a browser chrome mock or a caption sits — so the video
plates held 16:11 and the phone column ended up mixing two heights about 10% apart. The
base was moved to `16 / 11` instead, so every plate in the column is one height again.
The stills lose nothing by it: they are `object-fit: cover` on full-page captures, so a
taller box simply shows a little more of the page. It costs 65 px of extra height in a
room that already overflows a phone by design.

`.shot.has-video` still states `aspect-ratio: 16 / 11` of its own, which is now the same
as the base and therefore redundant. It is kept deliberately. If the base ratio is ever
changed again, the right failure is two plate heights in one column — visible, and
fixed in one line — rather than a recording silently cropped.

**The plate in hand wakes, and that now includes the stills.** Until this revision the
only thing that lifted a plate's grating and desaturation on the wide row was `:hover`
— `is-on` lit the outline and brightened the card's meta, but the picture itself did
not answer. That was survivable while every plate was a still; it stopped being so the
moment a video plate began waking on `is-on` and playing, because the one card that
responded to the arrows and the hand dial was the one that happened to have a recording.
So `.card.is-on` now clears both the grating and the filter, for `img` and `video`
alike, and the card re-veils as the hand moves off it.

**The stacked row already did this** and was left alone: `.card.is-mid` has cleared the
grating and the filter on a still since before this work. The fix is the wide row only
— which is also where it bit hardest, since a touch device above 900 px runs the wide
row and never fires `:hover` at all, so paging through the projects on an iPad moved the
counter and the dial and changed nothing on the plates.

**It is deliberately not held back until the cascade finishes.** Card one is `is-on`
from `setWorks(0, 'initialise')`, so it arrives unveiled while the rest fade their
gratings in behind it on the existing `1320ms + --sd` stagger. The alternative —
scoping the wake to `.track.rested` — was tried in reasoning and rejected: a video
plate in hand starts playing during the cascade, and holding its grating until the
arrival finished would have put a grating over moving footage for three seconds, which
is the one thing this revision set out to stop.

**One plate moves at a time.** On the wide row that is the card in hand (`is-on`, which
the hand dial and the arrows already drive); on the stacked row it is the card at the
middle of the screen (`is-mid`, which the existing observer already sets). Every other
video is paused *and wound back to zero*, so it rests on its own first frame rather than
freezing mid-wipe. Six loops running at once would be a shop window, and this is a row
of specimens; it is also the difference between one video decoder and six on a phone.

**Nothing plays unless the room is on screen.** A second observer watches `#works` at
`threshold: 0` — any sliver counts, deliberately, because the works room is twice the
height of a phone viewport and a fractional threshold would never fire on a long row.
Playback also stops when the document is hidden and when a case study is open, since
the row is then behind a backdrop blur.

**`preload="none"`** is what keeps the row cheap: the posters (12–62 KB each) are
fetched with the page, and a cut is fetched only when its plate first becomes the one in
hand.

---

## 3 · The case masthead

**Was:** `aspect-ratio: 21 / 8`, full-bleed, the image desaturated and dimmed
(`saturate(.62) brightness(.86)`) until hover or first scroll, a `::after` carrying the
grating and a bottom wash, a `::before` carrying a tall gradient to ground, and the
eyebrow, title and dek set over the lower third of the picture.

**Now, when a project carries a `caseVideo`:** `::before` and `::after` are off, there is
no filter at all, and `.case-mast-in` goes from `position: absolute` to static, so the
title sits **beneath** the recording. All three of those are the same decision — a
screenshot can take a title and a gradient over its lower third because nothing is
happening there, and a recording cannot, because the lower third is where the interface
being demonstrated keeps its controls. Holding the title over it would hide the thing
the reader opened the case to see.

**The band is no longer 21:8.** It takes the recording's own ratio, as a plain number in
`--case-arf`, set from the poster's intrinsic size the moment it decodes and corrected
from the video's `loadedmetadata` — both guarded on `cIdx`, so a late callback from a
project you have already paged past cannot resize the one you are looking at. A number
rather than a `w / h` fraction because the same custom property has to serve the height
cap below, and `calc()` can multiply by a number. The default, before either lands, is
**1.7778** — 16:9, which is two of the three cuts and the web's default — rather than
the old 21:8, so the correction is small; and the case panel's own 380 ms fade covers
it.

**The height cap is the one number here worth arguing about.** A 16:9 recording at full
bleed on a 1440 × 900 screen is 1440 × 810, and with the top bar that is 889 px of a
900 px viewport: the case opens on a full screen of somebody else's website with no
Stylos title anywhere on it. So:

```css
max-width: calc(min(64svh, 760px) * var(--case-arf, 1.7778));
margin-inline: auto;
```

The cap is stated as a **height** and converted to a width by the ratio, which is why
`--case-arf` is a number. **64svh** is the figure that leaves the eyebrow and the title
on screen at 900 px tall — the top bar takes about 79 px, 64svh takes 576, and the
remaining 245 is more than the title block needs. The 760 px ceiling stops the masthead
growing without limit on a tall display. The effect is that the 16:9 cuts become a
centred plate (1024 × 576 at 1440 wide) with ground either side and a `rule-soft`
hairline around them — the same edge the row plates have, which the recordings need
because a dark interface on a dark theme otherwise bleeds into the page — while the
21:8 Festivals cut, which asks for 1465 px and can only have 1440, stays full-bleed
exactly as the masthead always was. Each cut gets the treatment its own shape asks for,
and a portrait recording added later would be handled by the same two lines.

**Object-fit is `contain`, not `cover`.** With the box on the video's own ratio the two
are identical; `contain` is there as the guarantee that in the moment before the ratio
is known, or if a poster and its video ever disagree, the recording is letterboxed
rather than cropped. You never cut the evidence.

**The controls are a pair, and in full screen they hand over to the browser's.** The
corner holds pause/play and an expand button, 44 px each in the `.plus` and `.disc`
language, at 0.72 opacity until the masthead is hovered or the preview is holding — in
which case both lift together, since a stopped preview is a call to press something.
Native `controls` were not used in the page: the bar is loud over a designed masthead,
it cannot be styled, and of what it offers only pause and full screen mean anything for
a silent 8-second loop — there is no audio to set and nothing to scrub that waiting four
seconds would not reach. In **full screen** that calculation inverts: the page's design
is no longer on screen, the frame is large enough that holding on a particular moment
becomes worth doing, and an exit has to be findable. So entering full screen adds
`controls` to the video and hides the house pair; leaving removes them again. Escape and
the arrows are handed to the browser for the duration — without that guard, Escape would
have exited full screen *and* closed the case study behind it in the same keystroke, and
an arrow would have paged to another project underneath.

**Full screen is requested on `.case-media`, not on the video**, so that the element
carrying the house rules is the one promoted to the top layer; `:fullscreen` resets its
ratio and width cap and the video fills it. iOS Safari cannot do that — `requestFullscreen`
on a container is not available on iPhone — so the chain falls back to
`video.webkitEnterFullscreen()`, which is the one path that device offers and which
gives the native player. The button is only drawn when one of the three paths exists.

**The letterbox is forced to `#000` in full screen, and this was a real bug.** The video
element carries `background: var(--ground-deep)` so the box is never a flash of white
while the ratio settles — which is right on the page, where `--ground-deep` is the ink's
own near-black. On the **wax** theme `--ground-deep` is `#ded6c1`, a light cream. Since
the video fills the full-screen box and `object-fit: contain` letterboxes inside the
element, it is the *video's* background that paints those bars, not the container's — so
a wax reader would have got a 16:9 recording framed in two bright cream bands. The
`:fullscreen` rules set the video's own background as well as the container's.

**The control.** `preload="metadata"` (not `none`: the case is opened one at a time and
the metadata is what settles the band), autoplay muted and looped, with a round
pause/play button bottom-right in the `.plus` and `.disc` language, at 0.72 opacity
until the masthead is hovered or the video is paused. The video itself is also a toggle.
Native `controls` were not used: the bar is loud over a designed masthead, and it cannot
be styled. The button is what WCAG 2.2.2 asks for — a mechanism to stop motion that
starts on its own and lasts more than five seconds — and the case cuts are 7.4 to 11.3
seconds and loop.

---

## 4 · The previews switch

A looping video that starts by itself needs a stop, and the row's loops are inside
`<a>` elements where a nested button would be invalid markup. So there is one control
for the row rather than one per card: a mono micro-button under the works note, in the
same type as the footer's console key, reading **Pause previews** / **Play previews**,
with `aria-pressed`. It is `hidden` until the row actually contains a video, so a row of
stills gains no new chrome.

It sits in `.works-head` rather than in `.track-ui` because `.track-ui` is
`display: none` below 900 px, and a phone is exactly where an always-looping video
matters most.

The choice persists in `localStorage` under `stylos-motion`, alongside `stylos-ink`.
With nothing stored it follows `prefers-reduced-motion`: a reader who has asked for less
motion gets the row at rest with the switch reading *Play previews*, and the case study
opens on its poster with its button reading *Play preview*. Nothing autoplays for them,
and both are one press away. `STYLOS.motion()` reads it and `STYLOS.motion(false)` sets
it.

---

## 5 · The back office

The form is generated from the copy tree, so the five media fields appear in the panel
because they exist on the document — nothing had to be told about them. What was added
around them:

- **`normWork()`** guarantees `img`, `video`, `videoPoster`, `caseVideo` and
  `casePoster` are strings on every work, including works read from Firestore, which
  do not carry them yet. Without it the fields would be invisible in the panel for
  exactly the documents that need them.
- **The five read together.** `consKeys()` promotes them out of Firestore's key order to
  sit as a block immediately before `sections`, rather than scattered among the prose
  and buried after thirty-four case-study paragraphs.
- **A resolution line** above them, in a ruled box, saying what the two places will
  actually show — *Row plate · Looped video · sofia-sharomazova-carousel.mp4 · poster
  sofia-sharomazova-carousel.webp* — and updating as the fields are typed. This is the
  part that answers "either a video or a screenshot": the fallbacks are a chain, and
  a chain you cannot see is a trap.
- **A picker.** Each media field carries a `datalist` of the files already in `assets/`,
  split so the two video fields offer MP4s and the three still fields offer images.
  It is a suggestion list, not a constraint — a Cloudinary URL still types in freely.
  The list is built from `LOCAL_WORK_VIDEOS`, `LOCAL_WORK_IMAGES` and
  `UNASSIGNED_MEDIA`, which is where the EREN files sit until there is an EREN project
  to attach them to.

**The fallbacks.** `caseVideo` falls back to `video`, so one cut can serve both places.
`videoPoster` falls back to `img`. `casePoster` falls back to the row poster when there
is no separate case cut, and to `img` otherwise. A project with no `video` keeps its
screenshot and behaves exactly as it did before this revision.

---

## 6 · Local assets, and the slug that had moved

`LOCAL_WORK_VIDEOS` maps a slug to the four local files, and `applyLocalWorkAssets()`
fills them **only where the document leaves them empty** — unlike `img`, which the same
function overrides outright. The asymmetry is deliberate: the screenshots are the site's
own assets and the local copy should always win, whereas the videos are about to be
published from the Console and whatever Arkadiy puts there must beat whatever is mapped
here.

Finding this out cost a reload. The seed in `app.js` has Sofia's project at
`sofia-sharomazova`; **Firestore has it at `portrait-painter`**, and `applyRemote`
replaces `P` wholesale with Firestore's documents, so a map keyed on the seed's slug
matched nothing. The map is therefore keyed on both, and that is not a tidy-up waiting
to happen — it is what lets the page work whether or not the read replies. The other
two that have moved are `anna-connolly` → `story-artist` and `russian-lyceum` →
`independent-school`; neither has a video yet.

---

## 7 · The Content-Security-Policy

`media-src 'self' https://res.cloudinary.com` was added to the meta policy in
`index.html`. Video has its own fetch directive, and without it a `<video>` falls
through to `default-src 'self'` — so everything here would have worked from `assets/`
and then silently failed the day a Cloudinary-hosted MP4 was published from the Console,
with nothing in the page to say why. The same line belongs in the response header in
`SECURITY-AUDIT.md`, where it has been added too.

**One thing was hardened in passing.** The case masthead used to build its image as
`'<img src="' + p.img + '"'` — a Firestore value interpolated into an attribute with
neither escaping nor a scheme check, where the row plate beside it had used
`esc(safeHref(…))` all along. The rewritten `fillCaseMedia` passes every media URL
through both. The field is admin-only, so this was never an exposure; it was an
inconsistency between two lines of code doing the same job, and the new one does it the
way the old one should have.

---

## 8 · Verifying it

Serve the folder; do not open it from Finder. The browser pane will not do for any of
this — a hidden document never fires `requestAnimationFrame`, so the introduction never
finishes, and it refuses to play video at all. Drive the installed Chrome in real time
instead, as `CLAUDE.md` describes.

```js
STYLOS.media()        // what every project resolves to: plate, masthead, and the five fields
STYLOS.motion()       // the previews switch; STYLOS.motion(false) sets it
```

What was checked, at 1440 × 900 and 390 × 844, with no console errors in any pass:

- the plate in hand plays and the others rest at frame 0, on both the wide row and the
  stacked one;
- every plate in the stacked column measures 348 × 239 — one height, video and still
  alike — and the works room overflows a 390 × 844 phone by 1291 px, as that room does
  by design;
- the plate in hand on the wide row reads grating 0 and `filter: none` whether it holds
  a still or a recording, the ones beside it read 0.9 and 0.42 respectively, and the
  values swap as the arrows move the hand along the row;
- the switch pauses and rewinds every loop, writes `stylos-motion`, and reads back
  through `STYLOS.motion()`;
- the Sofia case opens at 1024 × 576 centred with the title beneath it, Festivals at
  1440 × 549 full-bleed, and a project without a video at the unchanged 21:8 with its
  gradient, grating and overlaid title;
- the case button pauses and resumes, and the row stays paused while a case is open;
- full screen enters on `#caseMedia`, fills 1440 × 900, swaps the house pair for native
  `controls`, and on leaving returns to 1024 × 576 with the pair back and pause/play
  still working; Escape inside full screen leaves the case study open;
- on the wax theme the full-screen letterbox computes to `rgb(0, 0, 0)` and not to that
  theme's cream `--ground-deep`;
- a case study without a recording carries no controls at all;
- under `prefers-reduced-motion` nothing starts by itself in either place, and both
  controls still work;
- no room overflows its viewport except the three that do so by design on a phone
  (works, studio, contact), and `STYLOS.figure().dist` is a number.

---

# Addendum — 2026-11-27 · the 3DAph recording, EREN, the order, and the seed

**What was asked:** push this build to `github.com/poikiloteros/stylos_tweaks`; add the
recordings made in the other session, replacing screenshots where there is a recording;
create the EREN project and draft its sections; order the row 3DAph, Festivals, EREN,
Sofia, then the rest. And: do not replace the live website at stylos.uk.

That last instruction is what shaped everything below, because of one fact that is easy
to miss — **stylos.uk reads the same Firestore project this build does.** Its HTML and
its JavaScript are served from GitHub Pages and are untouched by anything here, but its
*copy* is fetched at run time from `stylos-e0502`, which is the database the Console
publishes to. Publishing the new order and a new work would therefore have changed the
live site within a second of the button being pressed, without a line of its code moving.
So nothing was published. Firestore is exactly as it was on 2026-11-26.

---

## 9 · The switch that makes this build self-contained

`js/firebase.js` gains one line:

```js
const FB_ENABLED = false;

const FB_READY = FB_ENABLED && !!FB_CONFIG.projectId && /^AIza[\w-]{35}$/.test(...);
```

It had to be the *read* that was switched off, not merely the publishing, and the reason
is `applyRemote`:

```js
P.length = 0; Array.prototype.push.apply(P, w);
```

The remote read replaces the works array **wholesale**. Firestore holds five works and
their order; this build's seed holds six and a different one. So with the read live, the
row would have come back from the database every time — the new order discarded, EREN
absent from it altogether, and three of the four recordings still attaching, because
`applyLocalWorkAssets()` merges them by slug afterwards. The result would have looked
like a bug rather than a decision: most of the videos working, the order ignored, one
project missing.

Off, the page runs on the seed in `app.js`, which `CLAUDE.md` has always described as a
full fallback rather than a stub. Everything else is unchanged: the Console still edits,
still Applies, still Exports. **Publish reports no project**, which in a public preview
repository is worth having rather than worth apologising for — nothing served from
`stylos_tweaks` can write to the live database by accident.

**To put it back:** `FB_ENABLED = true`. One word, and the build reads Firestore again —
at which point the seed below stops governing and the live copy wins.

## 10 · The seed, re-synced — open item A16, closed

A16 said the seed had drifted from Firestore again, and it had, further than the note
suggested. The seed still called three works `sofia-sharomazova`, `anna-connolly` and
`russian-lyceum` where the database calls them `portrait-painter`, `story-artist` and
`independent-school`; it carried a seventh, `private-commission`, that the database does
not have at all; and it still gave the studio's address as Beaumont Street and its email
as `office@stylos.co` — **a domain that is not yours**, parked by somebody else and
accepting no mail. A preview repository carrying that address would have been the worst
kind of stale.

The live copy was read out of the running page with `STYLOS.seed()` before anything was
changed, and diffed field by field against the seed. Twenty-three differences, and they
fell into two kinds, which is why this was a merge and not an overwrite:

**Live is right about facts, and those were taken:** `studio@stylos.uk`; 17 Garford
Street, Oxford OX2 6UY; the footer's three columns (the seed still had a fourth,
*Elsewhere*, pointing at two `href="#"` placeholders); the meta title and description;
`What Stylos does` for the practice2 eyebrow; `About Stylos` for the studio one.

**The seed is right about spelling, and that was kept:** live has `choises` for
*choices*, `your data and and insights`, `3D models of ancient objects structures`
missing its *and*, `as far as its status allows` where the subject is plural, and
straight apostrophes where the rest of the page has curly ones. Someone corrected these
in the seed at some point and the corrections had never gone back the other way. They
are listed in `docs/OPEN-ITEMS.md` so they can be fixed in the Console, where fixing them
reaches the live site.

**One difference was decided on grounds of what this build can render.** Firestore's
studio paragraph marks the name as `{link|Arkadiy (Arik) Avdokhin|https://www.classics.ox.ac.uk/…}`.
This build's `TOKENS` has `ink` and `b` and no `link`, so `expand()` would have found no
handler and returned the token *as written* — braces, pipes and URL, in the middle of a
sentence. The seed's `{b|…}` form was kept instead. The name is bold here and a link on
stylos.uk. See §12: it is a symptom, not a one-off.

## 11 · The works, and the order

Six now, in the order asked for:

| | slug | plate |
|---|---|---|
| I | `aphrodisias-3d-epigraphy` | recording |
| II | `festivals-and-society` | recording |
| III | `eren` | recording |
| IV | `portrait-painter` | recording |
| V | `story-artist` | screenshot |
| VI | `independent-school` | screenshot |

The five that exist in Firestore carry **its** copy, not the seed's — their real titles
(*Portrait painter*, *Immersive story artist portfolio*, *Independent school*), their
real statuses, their real section text. `private-commission` is gone, because the
database does not have it and `CLAUDE.md` is explicit that the row is six and honest.
The `id` and `order` fields were dropped on the way in: in the file the array's own order
is the order, and those two belong to Firestore.

**The 3DAph recording** was carried in from the other session's `for Stylos/` folder
without re-encoding. It did not need any: 800 × 550 and 1440 × 810, the same dimensions
as EREN's, and 455 KB and 2015 KB against EREN's 575 KB and 1802 KB — the same ballpark
per second, from the same pipeline. Sixteen files in `assets/videos/` now, 7.8 MB.

`MEDIA_3DAPH` and `MEDIA_EREN` join `LOCAL_WORK_VIDEOS`, and `UNASSIGNED_MEDIA` is empty
for the first time — every file in `assets/videos/` is now spoken for by a project.
`LOCAL_WORK_IMAGES` was re-keyed to the live slugs; `sofia-sharomazova` is kept beside
`portrait-painter` as an alias, as the video map already did, so the page survives the
switch being turned back on.

**EREN's sections are drafted, not placeholder.** They are written from what the site
itself shows — forty-five inscriptions, twenty-one find places, the slip, the lay-flat
reading, the search that matches Latin and Greek without accents or brackets, the
*secure attributions only* filter, the second layer of places the texts name — and from
its own README and masthead: a Marie Skłodowska-Curie fellowship at the Faculty of
History, University of Warsaw, led by Dr Mariana Bodnaruk. Nothing in them is invented.
`img` is empty: the poster frames carry both plates, and there is no screenshot to fall
back to. If EREN is ever published to Firestore it will need one, because the deployed
build has no video and would show it veiled.

## 12 · The thing to deal with before any of this ships

**This build is two revisions behind the site.** `project gallery_tweaks` was copied
from `refactoring/production/`, and that folder is not the current line:

```
refactoring/production/js/app.js      100,349 bytes
refactored-16/js/app.js               103,908
refactored-17/js/app.js               121,280
https://www.stylos.uk/js/app.js       121,280   ← byte-identical to 17
```

The live site is revision 17. The recordings were built on a base that predates 16 — and
16, by `CLAUDE.md`'s own account, "fixed eight things in the split that were never
carried back to the single file", while 17 added the Console's Link and Bold buttons, the
image picker over `js/images.js`, `live` / `quote` / `quoteBy` on every work, and the
rich-text link handler whose absence §10 ran into.

So the missing `link` token is not a quirk of this build. It is the visible edge of a
two-revision gap, and it means **the video work cannot be deployed from here.** It has
to be forward-ported onto `refactored-17` — the row plate, the case masthead, the
previews switch, the Console's media block, the CSP line — and the Console parts are
where it will fight, because 17 rewrote that panel.

That port is a session of its own and is not attempted here. `stylos_tweaks` is a
preview of the recordings in place, which is what it was asked to be.

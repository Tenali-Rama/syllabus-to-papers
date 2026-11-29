# PATCH — student UX fixes (from Ritika's device critique)

Date: 2026-11-28 · Status: applied · Verified by: screenshot tests (phone 390px / tablet 820px+1180px / laptop 1440px)

Fixes the top issues a student reviewer raised after attempting
`intro-ai-machine-learning/run-001` on phone, tablet and laptop:

1. **Tablet experience (6/10 → fixed)** — the question navigator rail only appeared ≥900px,
   so an iPad portrait (820px) got the phone layout (floating button only) on a big screen.
   The sidebar/grid breakpoint is now **760px**, and the floating button is smaller (48px)
   so it collides less with marks pills and option text on phones.
2. **Timer feature (new)** — a minimal, student-set exam timer:
   - a compact chip in the header of every paper page (icon + label; just the icon on phones until running)
   - tap → bottom sheet with presets 30/60/90/120/180 min or a custom value → Start
   - running chip shows `m:ss`, tap → sheet to Pause / Resume / Reset
   - survives refresh (state in `localStorage` per paper), turns red "Time's up" at 0
3. **"Show answer" guard** — the reveal link no longer fires on a stray tap.
   First tap arms it ("Tap again to reveal the answer", pill style, auto-disarms after 3.5s);
   the answer only opens on the second tap. MCQ picks already stick, unchanged.
4. **Internal tag note leaked into page copy** — the generator's
   `Every question carries a tag (Mn, marks, Sk) = …` line was rendered on paper pages.
   `practice.front_matter` now strips it at build time (fixes all runs without touching
   append-only paper sources). Also: the answered state in the question grid is now
   green (distinct from the solid dark "current" cell).

## Files touched

| File | Change |
|---|---|
| `tool/site/style.css` | breakpoints 900→760 (rail/cols/body), fab 48px, answered-cell colour, timer chip + sheet styles, armed reveal style |
| `tool/site/practice.js` | two-tap reveal guard; exam-timer state machine (start/pause/resume/reset, persists per paper) |
| `tool/build_site.py` | `page()` accepts `extra_hd`; paper pages get the timer chip in the header and the timer sheet |
| `tool/practice.py` | `front_matter` strips the internal `(Mn, marks, Sk)` note line |

## Known, not fixed here (content-level, belongs to the generator)

- Q22-style questions whose options are inline `(A)…(D)` text instead of the option list
  — a SETTER/format issue in `papers/**.md`; fix belongs in the generator prompt/quality bar.
- Single-row instruction tables — same: content of individual paper markdown files.

## Pass 2 — remaining phone fixes (same day)

- **Reset guard** — "Reset this paper" now uses the same two-tap confirm
  ("Tap again to erase all answers", auto-disarm 3.5s); a stray tap no longer wipes answers.
- **Compact phone header** — below 760px the paper h1 drops to 1.28em and the meta line to
  .86em, so Q1 fits (with its options) on the first screen instead of starting below the fold.
- **Tighter option rows on phones** — below 760px options drop to 40px min-height with
  reduced padding, and question padding/font-size tighten slightly.

Verified by puppeteer at 390px: reset confirm wipes (0/37) while an armed-but-abandoned
tap keeps answers; first-screen capture shows all of Q1's options above the fold.

## Pass 3 — fab overlap, inline options, instructions (same day)

- **Floating button overlap (fully fixed)** — the 1/37 button now fades out while scrolling
  down and returns on scroll up (or near the top), so it no longer covers option text or
  marks pills on phones. Reduced-motion users get no transition.
- **Inline MCQ options** — `practice.transform` now expands one-line option runs
  ("(A) x (B) y (C) z (D) w") into proper option rows, so affected questions in existing
  runs (e.g. Q22 of intro-ai-machine-learning run-001) render and score as real MCQs
  without touching their append-only sources.
- **Prevention for future runs** — generator_pipeline.md gains mandatory constraints 9
  (options one per line; inline = automatic failure) and 10 (instructions table: one
  instruction per row); validate.py rejects inline-option lines in every run dated
  2026-11-28 or later.
- **Instructions rendering** — the thin single-column instruction table is normalised at
  build time into a proper list ("Answer all questions" / "The marks for each question are
  shown beside it."), so every run's folded instructions read correctly.

Verified by puppeteer at 390px: fab hides scrolling down / returns scrolling up; Q22
renders 4 tappable options and tapping B marks it correct (1/37 answered); instructions
render as a list; validate.py passes all 4 run dirs; no JS errors.

## Pass 4 — timer UI redesign (same day)

The bottom drawer with preset buttons is gone. The timer is now a small popover anchored
under the header chip:
- tap the chip → popover with a single "Minutes, e.g. 90" input + Start (Enter starts too)
- while running, the popover is one row: "44:59 left · Pause · Reset" (Resume replaces
  Pause when paused)
- closes on outside tap or Esc; reset also closes it; per-paper persistence unchanged

Verified by puppeteer at 390px: Enter-start shows 44:59 on the chip and closes the
popover; pause shows "Paused at 44:58"; outside-click and Esc both close; reset clears
the chip; no JS errors.

## Pass 5 — guard buttons redesign (same day)

"Show answer" and "Reset this paper" are no longer underlined text links. Both are now
proper buttons in the site's existing visual language (1px border, 8px radius, 38px
height):
- **Show answer**: neutral outline button with an eye icon
- **Reset this paper**: red-tinted outline button with an undo icon — destructive
  intent is visible before any interaction
- **Armed (second-tap confirm)**: the reveal button fills solid dark ("Tap again to
  reveal"), the reset button fills solid red ("Tap again to erase all answers") — the
  confirm state is unmistakable, and both auto-disarm after 3.5s back to idle

Verified by puppeteer at 390px: reveal arm→confirm shows the answer, reset arm→confirm
wipes answers (0/37), a stray armed tap disarms and keeps answers; no JS errors.

## Pass 6 — reading experience overhaul (same day)

- **"Question Paper" title** — paper pages now carry a plain h1 like the study guide's
  "Study guide"; the generator's long course-name title was leaking onto the page via a
  front-matter boundary bug (body starts with a newline, so the h1 never matched the
  drop logic) — fixed in `practice.front_matter`.
- **Cards instead of dividers** — questions are soft rounded cards (border, 12px radius,
  whitespace between) and section headings are tinted chips; the wall of hairline
  dividers is gone, so questions and sections separate clearly.
- **Timer on study guides too** — the timer chip and state now work on every study guide
  (state is per-page-path as before).
- **Timer input in the frozen top bar** — when idle, tapping the chip puts the
  "Minutes, e.g. 90" input + Start directly in the sticky header (no popover); the
  small popover remains only for pause/resume/reset while running.
- **Literata for reading content** — question text, answers and the study guide switch
  to Literata (Google's ebook-reading serif; self-hosted variable font), chosen for
  calm long-session reading; the UI stays Source Sans 3.
- **Study-guide emphasis** — bold text gets a tinted chip, italics a heavier weight, so
  bold/italic/highlight are visually distinct.
- **Reading % chip** — study guides show a scroll-progress percentage in the top bar
  (0→100%), mirroring the paper's answered counter.
- **"In this guide" rail** — numbered items, calmer spacing, and the current section
  highlights while scrolling (scroll spy).
- **Question grid/panel** — rounder cells, raised panel with border, thicker progress bar.

Verified by puppeteer at 390px + 1440px: title present; timer input sits inside the
frozen bar and fits (no overlap with the theme toggle); 90-min Enter-start works;
study page shows the % chip (41% mid-read, 100% at end), TOC scroll spy marks one
active item; no JS errors.

## Pass 7 — tone-down pass (same day)

- **Starter meta-instruction removed** — "Every worked number above … then attempt the
  … paper cold" is stripped at build time (existing runs fixed without touching sources);
  generator_pipeline.md constraint 11 bans it and validate.py rejects it in runs dated
  2026-11-28+, so it can never appear again.
- **"Start the … paper" CTA redesigned** — the heavy dark full-width bar is now a quiet
  outline button ("Next: the Easy paper ›") in the site's standard button language.
- **Question grid reverted** to the original calm cells (gap 8, radius 6, no panel border).
- **Question boxes reverted** to hairline dividers — the boxed-card look was rejected;
  back to space + thin rules, minimal.
- **Guard buttons reverted to plain links** — no icons, no fills; the two-tap confirm
  remains but armed state is just a label change with a quiet red tint.
- **Progress line under the frozen header** — a 3px teal line: scroll % on study guides,
  answered % on papers (drives with each answer).
- **Breadcrumb accent** — the trail is quiet grey, and only the current page carries the
  teal accent.
- **Font: Literata → Lora** — calmer and less "book-design"; still a variable serif,
  self-hosted.

On shadcn: it's a React/Tailwind component library and this site is deliberately
dependency-free vanilla CSS, so it can't be used directly — but its design language
(neutral greys, 1px borders, quiet fills) is what these passes converge toward.

Verified by puppeteer at 390px: guard arm→confirm in plain style, answered-% bar moves
(5.4% after one MCQ), study end shows 100% chip + full bar, meta-instruction gone,
validate.py passes, no JS errors.

## Pass 8 — guide readability, GitHub dark, guard-state bug (same day)

- **Study-guide blocks colour-coded** — definitions get a blue left bar + faint blue tint
  with a small-caps WHAT IT IS tag; pitfalls get red + PITFALL tag; topic headers (h3)
  get size, a blue left bar and real breathing room. The four block types are now
  distinguishable at a glance.
- **Guard-state bug fixed** — confirming "Show answer" cleared the armed flag but left
  the armed class and "Tap again…" label, so after a reset those questions showed the
  guard instead of the button. Confirm now restores the idle button state fully
  (verified: reveal → reset → button reads "Show answer", no armed class).
- **Grid answered state neutralised** — answered cells are solid dark again, not green
  (green wrongly implied "correct"; the site only knows "attempted").
- **Accent colour swapped to blue** — light #0969da, dark #58a6ff (breadcrumbs-current,
  question numbers, progress line, TOC numbers, topic bars).
- **Dark mode is GitHub dark** — bg #0d1117, text #e6edf3, borders #30363d, muted
  #8b949e, surface #161b22, success #3fb950, danger #f85149.
- **Question separation improved within the divider layout** — more vertical padding
  per question and the question number now carries the accent colour.

Verified by puppeteer at 1440px: reset bug repro fixed; dark paper and dark guide
screenshots clean; validate.py passes; no JS errors.

## Pass 9 — GitHub identity + speed (same day)

- **Root cause of the slowdown** found: the font stack had grown to six variable-woff2
  files (~239KB on disk) across three families, including Source Serif 4 that was no
  longer referenced at all. The site now ships ONE family — **Jost, the open-source
  Futura revival** (per request) — two files, ~56KB transferred, preloaded in <head> so
  text never flashes a fallback. Total page weight ~230KB including KaTeX.
- **GitHub look in both modes** — light mode is now GitHub light (bg #fff, text
  #1f2328, borders #d1d9de, surface #f6f8fa, muted #59636e); dark stays GitHub dark.
- **Accent moved to GitHub purple** — #8250df light / #ab7df8 dark (breadcrumb-current,
  question numbers, progress line, TOC, topic bars).
- Lora and Source Serif 4 dependencies removed.

Verified by puppeteer: ~230KB total page weight, fonts 56KB, light+dark screenshots
clean; validate.py passes.

## Pass 10 — font research + decision: Inter (same day)

Jost (Futura revival) was rejected in use. Researched by measuring the latin variable
woff2 payloads of the realistic candidates on this exact site:
- Inter 96KB (48 normal + 52 italic) - designed for on-screen long reading, tall
  x-height (readable from distance), the de-facto standard for UI/docs sites, native
  fit with the GitHub aesthetic
- IBM Plex Sans 96KB - warm humanist, but busier at small sizes
- Public Sans 55KB - smallest, but flatter and less crisp
- Jost 57KB - geometric Futura clone, rejected by the reader

Decision: **Inter Variable, one family** (normal preloaded; italic fetched on demand,
only pages that actually use italics pay for it). Lora/Jost/Source Serif 4/Public
Sans/IBM Plex all removed from node_modules and the build.

Measured after the swap: ~272KB total page weight incl. KaTeX css+fonts on a formula-
heavy paper; fonts 48KB blocking + italic on demand. validate.py passes; light+dark
screenshots verified.

## Pass 11 — reading font research + boxless options (same day)

- **Reading font: Newsreader Variable** (58KB normal, italic on demand). Research
  process: Charter (Butterick's top screen-body-text pick) is not on fontsource; among
  available candidates measured - Newsreader 58KB, Vollkorn 47KB, Merriweather 97KB -
  Newsreader is the one engineered specifically for long-form reading (Production Type
  for the Google News Initiative). Inter stays for UI chrome; Newsreader serves
  questions, answers and study guides, preloaded alongside Inter.
- **MCQ options: quiet rows instead of boxes** - the bordered boxes added visual
  complexity. Options are now plain rows (letter + text, hover tint); when answered,
  correct/your-answer get a whisper-light green/red tint plus an inline
  check/cross label. Same information, a fraction of the visual noise.

Verified by puppeteer at 1440px light+dark: boxless rows with correct/your-answer
tints, Newsreader across paper + guide, validate.py passes, no JS errors.

## Pass 12 — hashtags on tags + Linear indigo accent (same day)

- Tags everywhere (course-list rail, course pages, inline tag chips) now render with a
  "#" prefix in the accent colour (# machine learning, # python).
- Accent moved from GitHub purple to **Linear indigo**: #5e6ad2 light / #8f96f3 dark —
  softer and calmer against the GitHub neutrals in both modes, still clearly visible.

## Pass 13 — Atkinson Hyperlegible Next, keyboard control, options v3 (same day)

- **Reading font: Atkinson Hyperlegible Next** (34KB normal + 38KB italic — smaller than
  Inter). Designed by the Braille Institute specifically so every letterform is
  distinguishable; matches the "readable from distance" requirement directly. Newsreader
  replaced after one iteration; Inter keeps the UI chrome.
- **MCQ options v3** — separated rows with round letter badges and thin dividers between
  options; hover tint; answered states keep the light green/red tint + inline labels.
  Clearly distinguishable without reintroducing boxes.
- **Keyboard control** (all pages; typing in inputs never triggers shortcuts):
  - j / k: next / previous question (papers) or section (guides), with landing flash
  - a b c d or 1 2 3 4: pick that option on the current question
  - s or Enter: reveal the answer on the current written question (two-tap guard intact)
  - t: toggle the timer; ? or Esc: help overlay listing everything
- **Question grid numerals in monospace** — tabular digits suit the grid; zero bytes
  (system mono stack).

Verified by puppeteer at 1440px: j navigates + flashes, letter pick works, s arms then
reveals the current written question, help overlay opens (?)/closes (Esc/click), timer
via t, typing in the timer input doesn't trigger shortcuts, guide j/j lands with TOC
spy active; validate.py passes; no JS errors.

## Pass 14 — home gallery, palette v3, Linear timer, list keyboard nav (same day)

- **Grid font reverted** — the monospace numerals were rejected; back to the default face.
- **Home page is now a gallery** — course cards (Notion-style grid: title, tag line,
  question count) instead of list rows. The search/filter JS is untouched: cards are
  still `.row` elements, so hiding/marking continues to work.
- **Keyboard on list pages** — j/k (or arrows) walk the visible rows with a highlighted
  selection, Enter opens the selected course/paper. Search suggestions keep priority:
  while the suggestion dropdown is open, keys stay with search. Typing in inputs never
  triggers shortcuts.
- **Timer redesigned in Linear's ghost language** — borderless text buttons, accent
  primary Start, tighter popover. Fixed: the running-state row never un-hid itself
  (tpanel toggled the buttons but not the wrapper), which rendered an empty popover.
- **Palette v3** — dark background is blue-tinged (#0d1522, surfaces #172233, borders
  #2b3a52, muted #92a0b3); accent is a calm focus teal (#147d74 light / #4cc2b8 dark).
- **Light-mode base weight bumped to 450** so Atkinson carries more presence on white.

Verified by puppeteer at 1440px: gallery renders + keyboard selection + Enter opens a
course; dark timer popover shows "59:59 left · Pause · Reset" (wrapper-visibility bug
fixed); validate.py passes.

## Pass 15 — section clarity + reveal-answer styling (same day)

- **Section markers made unmissable** — paper section headings are now accent-tinted
  chips with a solid accent left bar (Section A/B/... in the accent colour). Root cause
  of "Section A is not marked": section h2s had no scroll-margin-top, so when scrolling
  or jumping landed on a section, the heading slid under the frozen header and vanished.
  All five sections verified visible at their landing positions.
- **Guide "reveal answer" restyled** — the plain lowercase text is now a small-caps
  accent label (REVEAL ANSWER) with an underline, matching the site's tag/label language;
  the opened answer keeps its tinted panel.

Verified by puppeteer at 1440px: section chips visible at scroll-landing, guide labels
styled; validate.py passes.

## Pass 16 — grid numerals + cozy progress (same day)

- **Grid numerals** — smaller (.82em) and thicker (weight 650) so they sit properly
  inside the 40px cells instead of nearly filling them.
- **Progress bars, cozy edition** — the under-header line is now a soft gradient with
  rounded end-cap and a little knob dot riding the tip (with a gentle glow); the
  rail/sheet progress bars get the same gradient treatment. Reduced-motion keeps them
  static.

Verified by puppeteer at 1440px, light + dark; validate.py passes.

## Pass 17 — premium gallery + dark rebalance (same day)

- **Home gallery v2 (shadcn-inspired)** — course cards gained a rounded initial-avatar
  chip tinted with the accent, larger title, muted tag line, and a footer divider above
  the question count; hover lifts the card 2px with an accent-tinted border and a soft
  shadow. Each card carries its initial via data-i (build_site).
- **Dark rebalanced** — #101418 background (near-black with a hint of blue), surfaces
  #1a2028, borders #2a313b, muted #98a2ae — the blue tinge dialed back to a whisper.

Verified by puppeteer at 1440px, light + dark incl. keyboard selection and hover;
validate.py passes.

## Pass 19 — list view v2, gallery retired (same day)

The gallery was rejected ("AI slop") - list view is the right pattern for this content,
so the gallery CSS/markup is gone (avatar data-i included) and the list got a real
upgrade instead:
- rows: comfortable padding, soft thin dividers, rounded hover/kbsel states
- title + inline #hashtags beside it, question count + chevron right-aligned in
  tabular numerals; chevron turns accent on hover/selection
- keyboard selection: tinted row + accent inset bar (visible in light mode too)
- milestone-dot progress line from the previous pass included (dots light at
  25/50/75%, knob rides the tip)

Verified by puppeteer at 1440px, light + dark: rows, # tags, chevron, kbsel highlight;
validate.py passes.

## Pass 18 — Things 3 theme (same day)

Full palette re-skin to Things 3's design language:
- light: white canvas, calm grays (#1d1d1f text / #85858b muted / #e8e8ec separators /
  #f6f6f8 surfaces), signature Things blue #4778c2
- dark: Things' warm dark grays (#1c1c1f bg / #28282c surfaces / #333338 borders),
  lighter blue #6f9ce0, softer ok/no (#4cc38a / #e5484d)
- answered grid cells are now filled Things-blue with a white numeral - the site's own
  "checked todo" moment; current cell keeps its outline

Verified by puppeteer at 1440px light + dark; validate.py passes.

## Pass 20 — grid pulse + minimal hairline progress (same day)

- **Grid "current question" state rebuilt** — the old outline-ring animation was
  invisible in practice. Now the current cell tints accent-blue with an accent border
  and plays a scale + expanding-ring pulse on arrival; if the cell is also answered,
  the Things-blue fill stays on top. Reduced-motion keeps it static.
- **Progress line simplified** — dots + knob + gradient retired (gimmicky); it's now a
  flush 3px accent hairline directly under the header. Answered % on papers, scroll %
  on guides, nothing else.

Verified by puppeteer at 1440px light + dark: mid-pulse capture shows the expanding
ring; answered cells keep the blue fill; hairline fills with answers; validate.py
passes.

## Pass 21 — authentic Things palette (same day)

The Things theme wasn't properly replicated - this pass lifts the actual palette from
colineckert/obsidian-things (the canonical Things-for-Obsidian theme, 1k stars):
- light: #ffffff bg, #222222 text, #707070 muted, #ebedf0 borders, #f6f7f8 surfaces,
  Things blue accent #3d82e6 (hsl 215 75% 60%), ok #0cb54f, no #e4374b
- dark: #1c2127 bg, #282c34 surfaces, #35393e borders, #dadada text, #999999 muted,
  lighter blue #6b9fe9 (hsl 215 75% 70%), ok #44cf6e, no #fb464c
The difference is night-and-day in dark mode: the blue-tinged guess is gone, replaced
by Obsidian Things' exact cool dark grays.

Verified by puppeteer at 1440px light + dark; validate.py passes.

## Pass 22 — candy progress bar (same day)

Progress line v3: thicker (8px) with its own identity - a slowly shimmering pastel
gradient (sky blue → lavender → mint, looping) independent of the accent colour, a
bouncy white knob with a lavender ring that springs forward on every answer, and
reduced-motion falls back to a static accent bar.

Verified by puppeteer at 1440px dark + light (11/37 answered, bar at ~30%).

## Pass 23 — GitHub neutrals restored, calmer progress (same day)

- Neutrals back to GitHub (light #fff/#1f2328/#d1d9de/#f6f8fa; dark #0d1117/#e6edf3/
  #30363d/#161b22, ok/no #3fb950/#f85149) - Things' grays were replaced, its blue
  accent (#3d82e6 / #6b9fe9) stays.
- Progress bar keeps its shape (8px, bouncy white knob) but the shiny pastel shimmer
  is gone: calm blue gradient (55% bg -> accent) with a blue-ringed white knob;
  shimmer keyframes removed, reduced-motion = no transition.

## Pass 24 — paper top-section parsing fix (same day)

Fixed the long-standing front-matter boundary bug at its root: split_frontmatter leaves
a leading newline on the body, so FIRST_PART matched the title line itself, the head
came out empty, and the meta line + instructions table leaked into the questions
markdown (double "Instructions", misplaced meta). practice.front_matter now strips
leading newlines before scanning; instructions_md no longer prints its own
"Instructions" heading (the summary already says it).

Paper top now reads: Question Paper → meta line → folded Instructions. Verified by
screenshot; validate.py passes.

## Pass 25 — all round-2 student issues fixed (same day)

Ritika's re-review flagged 8 issues; all fixed and verified:
1. **MCQ misclick lock-in** — answers are now changeable: picking another option
   re-grades and the grid cell updates (blue = correct, red = wrong).
2. **Fake-slider knob** — removed from the progress line; clean gradient fill only.
3. **Timer popover** — has a × close button now.
4. **Grid states** — correct answers fill blue, wrong answers fill red, written
   answers neutral; current question keeps its tint+ring pulse. All three states
   distinguishable at a glance.
5. **Phone "Why" clipping** — option rows wrap (the ✓/✗ label drops below the text
   instead of squeezing it), and answer boxes go full-width on phones.
6. **Phone home rows** — title, tags, and count stack neatly instead of interleaving.
7. **Tags rail counts** — sit compactly beside the tag, no 250px float.
8. **Keyboard discoverability** — a one-time "Tip: press ? for keyboard shortcuts"
   toast on first paper visit (stored flag, click or auto-dismiss).

Verified by puppeteer at 1440px + 390px: re-pick re-grades and updates the grid,
fab auto-hides after reading pause, timer close works, no JS errors; validate.py
passes.

## Pass 26 — rocket tip + phone list layout (same day)

- Progress tip character: the knob dot is now a tiny rocket emoji riding the tip of
  the bar (accent-independent, drop-shadowed; bounces along with the fill).
- Phone list rows rebuilt: display-block layout with the question count pinned
  top-right, title and #tags flowing below - no more collisions between long titles
  and the count (118px right reserve).

Verified by puppeteer at 1440px (rocket rides the bar after answers, light+dark) and
390px (stacked rows, no overlap); validate.py passes.

## Pass 27 — paper-plane progress tip (same day)

Raw emoji rejected. The progress tip is now a drawn paper-plane icon (Feather "send"
glyph) rendered via CSS mask in the accent colour - matches the site's icon language,
no emoji, no image file. It sits tilted at the tip of the bar and slides along with
the bouncy fill animation.

Verified by puppeteer at 1440px light + dark; validate.py passes.

## Pass 28 — smiley face on the progress tip (same day)

The tip character is now a tiny face: accent-blue circle with two eye dots and a
smile arc painted via radial-gradients (no mask quirks; pure background layers).
It rides the tip of the bar and springs along with each answer. Reduced-motion
keeps it static.

Verified by puppeteer zoom crops, light + dark; validate.py passes.

## Pass 29 — cleanup (same day)

Removed a stale duplicate smiley rule that had survived an earlier pass and was
overriding the paper-plane tip (cascade order). The plane now renders correctly:
accent-coloured Feather send glyph via CSS mask, tilted at the tip, sliding with the
bouncy fill.

Verified by puppeteer high-DPI crop; validate.py passes.

## Pass 30 — plane presentation + touch targets + tablet band (same day)

- **Progress tip presented properly** — plane mask padded (viewBox -3 -3 30 30, no
  glyph clipping), sized 20px, offset clear of the bar's rounded cap, drop shadow
  strengthened. High-DPI crop verified.
- **Touch targets** — grid cells 44px (46px in the sheet), options min-height 44px
  on phones (recommended minimum for touch).
- **Tablet band (760-1100px, iPad/Xiaomi Pad class)** — rail slimmed to 210px,
  gutter 32px, wrap padding 26px.

Verified by puppeteer: high-DPI tip crop, 390px options (44px min-height),
800px pad layout (rail + grid + answered cells all rendering); validate.py passes.

## Pass 31 — phone home overlap fix (same day)

The count ("114 questions") was colliding with course titles on phones: a later
cascade rule (`.rows .row{padding:14px 6px}` from the tightening pass) was overriding
the phone row's 118px right reserve. Consolidated winning rule appended at the end of
the stylesheet: block layout, 118px right reserve, count pinned top-right.

Verified: title box right edge (211px) clears count left edge (252px) — no overlap;
screenshot confirmed; validate.py passes.

## Pass 33 — TOC hover underline + plane z-index (same day)

- Old duplicate TOC rule forced text-decoration:underline on hover in "In this guide" —
  removed (both copies); hover now shows the calm tinted highlight only.
- Progress line z-index raised 9 → 11 so the paper-plane tip never slides under the
  sticky header while scrolling.

Verified: TOC hover decoration none + tinted highlight; plane fully visible at the tip
during scroll; validate.py passes.

## Pass 33 — time's-up alarm, visible emphasis, tablet/phone TOC strip (same day)

- **Time's-up alarm** — when the timer expires: a double high-low chime plays three
  times (Web Audio oscillators, no assets) and the browser speaks
  "Time's up! Time's up!" via speechSynthesis. Chip shows "Time is up".
  Verified: forced 1.5s expiry → chip flips to "Time is up", no JS errors.
- **Guide emphasis actually visible** — strong chips were grey-on-grey (invisible in
  both modes); now accent-tinted (13% Things blue) in light and dark.
- **"In this guide" redesigned for <=1100px** — instead of the awkward rail, guides
  get a horizontal pill strip above the content: numbered scroll-spy pills,
  horizontally scrollable, active pill accent-bordered. Works on tablet portrait,
  tablet landscape, and phone.
- **Plane hidden at 0%** — the tip character no longer pokes out at the left edge of
  an untouched bar; appears with the first answer / first scroll.

Verified by puppeteer at 1440/800/390px; validate.py passes.

## Pass 34 — double bottom divider fixed (same day)

Papers end with a `---` before the answer key; after the key is split off, that stray
rule rendered as a second divider below the last question's own border. transform()
now strips trailing `---` from the question markdown. Verified: single divider at
paper bottom across all pages (build-wide fix); validate.py passes.

## Pass 35 — tablet-vertical overhaul verified + popover placement (same day)

- Full audit at 800x1280 (tablet portrait) across home/paper/guide/course: no layout
  breaks, no horizontal overflow (only KaTeX glyph edges), pill TOC strip, rail grid,
  keyboard tip all rendering correctly.
- **Timer popover placement** — it was covering the question-grid rail on tablet
  portrait/laptop (fixed to the viewport's right edge, right on top of the rail).
  Now offset: right 240px in the 760-1100px band, 256px above 1100px - always clear
  of the rail. Verified at 800px, 1280px, 1440px.
- Also fixed during the audit: stale duplicate http servers were serving a mix of
  repo-root 404s and the real site (explains earlier flaky test captures).

## Pass 34b — compatibility + cache-busting (same day)

Root cause identified for the "messed up on my tablet" report: two issues stack on
real Xiaomi/Android browsers:
1. **color-mix() backgrounds** — unsupported on older Chromium builds (many Xiaomi
   browsers ship older engines); every declaration silently failed, stripping the
   tinted backgrounds from section chips, guide blocks, grid states and the progress
   fill. Every color-mix background now has a solid fallback declared before it.
2. **Stale cache** — deployments update CSS/JS without changing their URLs, so
   browsers can serve days-old files mixed with new markup. style.css and practice.js
   are now served with ?v=YYYYMMDD-HHMM cache-busting params; every deploy forces a
   fresh fetch.
Also restored the .gr .w grid wrong-state rule lost in duplicate-block cleanup.

Verified: re-pick flow, fab idle-hide, timer close, fallback rendering, cache-busted
asset URLs; validate.py passes.

## Pass 35b — tablet-vertical guide blowout fixed (same day)

Root cause of the "messed up completely on tablet vertical" report on guides: the
"In this guide" aside kept its desktop `align-self:start`, so inside the new
column-flex layout it sized to its 2344px content and blew the whole page out
horizontally (the pill strip never got to scroll). Fixed: aside stretches, is capped
at 100%, and the section/strip chain gets min-width:0. The strip now scrolls inside
the viewport at 800/834/768px portrait. (Remaining "overflowing elements" are hidden
KaTeX screen-reader markup and the strip's own scrollable edge - intentional.)

## Pass 36 — sticky pill strip specificity fix (same day)

The fixed-bar rule for the ≤1100px guide strip was being beaten by the pill rule's
`position:static` (`aside.rail` = higher specificity), so the strip scrolled away with
the page — the "not visible at all when scrolling" report. The fixed rule now matches
`>aside.rail` (equal specificity, later in file = wins). Verified: strip pinned at
y70 under the header at deep scroll on tablet portrait and phone.

## Pass 37 — search bar redesigned (cmdk / Linear style) (same day)

- Input: tinted surface, 10px radius, muted placeholder, **accent focus ring**
  (3px soft ring + accent border), icon turns accent while focused.
- kbd chip: monospace "/" hint, hides on focus and on touch devices.
- Suggestions: layered panel (12px radius, 6px inset, two-layer shadow), rounded
  items with accent-tinted hover/selection, lighter group headers.
- Phone: search owns the header - full width, 44px tall, 12px radius; tablet band
  inherits the same field.
- Ctrl/Cmd+K already focuses search from anywhere on the home page (existing).

Verified by puppeteer at 1440px (idle/focus/suggestions, light + dark) and 390px
(phone focus ring, full-width field).

## Pass 38 — dropdown icons + footer + empty state (same day)

- Suggestion rows: leading icon chip per group (book = Courses, file = Papers,
  ? = Questions, clock = Recent), chip turns solid accent with white icon on
  hover/selection.
- Footer bar in the panel: "↵ open · esc close" key hints.
- Empty state styled: centred muted "NO MATCHES" panel.

Found + fixed during verification: a missing SUG_ICONS definition (patch script
failure) threw ReferenceErrors and silently killed the dropdown — search-index
suggestions never appeared. Now verified: 12 items with icons, footer, empty state,
no JS errors, light + dark.

## Pass 37b — double divider at section boundaries fixed (same day)

Every paper's markdown carries standalone `---` separators between module sections.
After the answer-key split those painted a stray `<hr>` ~20px under the last
question's own border-bottom — the "double line" at every section boundary.
transform() now strips all standalone `---` lines from the question body (section
chips already mark the boundaries). Verified: single divider, `<hr>` count 0 in
rendered papers; validate.py passes.

## Pass 39 — answer box recoloured (same day)

The answer box was green (ok tint + green bar) — it read as "you answered correctly"
even when the answer was revealed after a wrong pick, or in guides where there's no
right/wrong at all. It's now a neutral accent **information panel**: Things-blue left
bar + faint blue tint + small-caps ANSWER/WHY label. True green/red stays only where
it's semantically real: the MCQ option marks and the grid cells.

Verified by puppeteer, light + dark, incl. the wrong-answer case (grid cell red,
option marked ✗, answer box neutral).

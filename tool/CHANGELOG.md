# Changelog

All notable changes to the site (tool/ + content pipeline) are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/) conventions; entries
are grouped by theme rather than by individual commit.

Detailed history: `git log` — the overhaul ran as 40 screenshot-verified passes
on 2026-11-28, each a separate commit with its own verification notes.

---

## 2026-12-20 — syntax highlighting for code blocks
- Pandoc was already emitting skylighting `sourceCode` token spans (kw/st/co/…), but no stylesheet styled them, so every code block rendered in plain text colour. `tool/site/style.css` now styles all token classes with a GitHub-ish palette, light and dark (`html[data-mode=dark]` overrides), scoped to `.sourceCode` so inline `code` and non-highlighted `<pre>` blocks are untouched. Applies repo-wide (paper pages, study guides, sample papers); new guides get highlighting for free from fenced blocks with a language tag.

## 2026-12-20 — per-course sample-paper label
- Sample papers are titled "Professor's Sample Paper" site-wide; that name doesn't fit every sample (e.g. contest practice sets). A sample.md can now override it with frontmatter: `paper_label:` (page h1, title, question sheet) and `paper_label_short:` (breadcrumbs, search index, course cards, home rows, and the study guide's "Next" link). Default remains the professor wording, so existing courses are unchanged. First user: the ICPC practice set ("Practice Set" / "practice set").

## 2026-11-28 — UX overhaul (site v1 redesign)

### Added

- **Exam timer** — header chip on papers and study guides; student-set minutes,
  pause/resume/reset, per-paper persistence, time's-up double-chime + spoken
  "Time's up!" (Web Audio + speechSynthesis, no assets).
- **Keyboard control** — `j`/`k` navigate questions/sections, `a`–`d`/`1`–`4` pick
  answers, `s`/`Enter` guarded reveal, `t` timer, `?`/`Esc` help overlay; typing in
  inputs never triggers shortcuts. One-time discoverability toast.
- **Guarded two-tap reveal and reset** — stray taps never spoil answers or wipe
  attempts; armed state is a quiet red-tinted label change.
- **Search suggestions** — group icon chips (course/paper/question/recent), footer
  key hints, styled NO MATCHES panel; input restyled as a cmdk/Linear command bar
  with accent focus ring, monospace `/` chip, Ctrl/Cmd+K support.
- **Guide navigation ≤1100px** — horizontal pill TOC strip pinned under the header
  (scroll-spy, accent active pill) replacing the awkward side rail.
- **Progress line** — gradient fill under the header: answered % on papers, scroll %
  on guides, paper-plane tip riding the bouncy fill.
- **Fonts** — Inter (UI) + Atkinson Hyperlegible Next (reading), self-hosted.

### Fixed

- front-matter boundary bug: meta line and instructions leaked into question
  markdown (leading-newline scan bug).
- Double divider at section boundaries (stray `---` rules after the key split).
- MCQ misclick lock-in: answers are now changeable; grid shows blue = correct,
  red = wrong, neutral = written/revealed.
- Guide aside 2344px blowout on tablet portrait (column-flex min-width chain).
- Timer popover covered the question-grid rail on tablet/laptop (band offsets).
- Guard confirm left stale armed class after reset (stale "Tap again…" buttons).
- SUG_ICONS ReferenceError silently killed search suggestions.
- Plane tip clipped by the sticky header (z-index) and by its own mask (padded
  viewBox); fab covered text at reading pause (auto-hide after 1.8s idle).
- TOC hover underline (legacy duplicate rule); phone home title/count collision
  (cascade padding override).

### Changed

- **Palette** — authentic Things 3 colours (light `#fff`/`#222`/`#ebedf0`, accent
  `#3d82e6`; dark `#1c2127`/`#282c34`/`#35393e`, accent `#6b9fe9`) over
  GitHub-neutral surfaces; ok/no `#0cb54f`/`#e4374b` (light), `#44cf6e`/`#fb464c`
  (dark).
- **Answer box** — neutral accent info panel (blue bar + tint + small-caps label)
  instead of green, which falsely implied a correct answer; green/red reserved for
  MCQ marks and grid cells.
- **Breakpoints** — navigator rail 900→760px; new 760–1100px tablet band (210px
  rail, popover offsets); 44px touch targets.
- **Build pipeline** — `style.css`/`practice.js` served with `?v=` cache-busting
  params; solid fallbacks for every `color-mix()` background (older mobile
  engines); generator's internal tag-note lines and standalone `---` separators
  stripped at build time; pruned 3 unused font packages.

### Iteration log (pass order)

The overhaul ran as 40 screenshot-verified passes in a single day; every pass is a
commit with full details in `git log`. Order of work: tablet/phone fixes → timer →
guard redesign → reading overhaul (fonts, palette) → keyboard control → search
redesign → Things palette → final polish and bug sweep.

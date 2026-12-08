# Architecture Decision Record

*Append new decisions at the bottom. When superseding an earlier decision, add a new entry and mark the prior entry `Superseded by D-n`.*

---

### D-1 · 2026-11-22 · Static site on GitHub Pages built with Jekyll

**Decision:** Use GitHub Pages and Jekyll with no local Node/bundler build requirement for editors.

**Why:** Free static hosting with automatic rebuilds on commit, shared layouts/includes, and structured `_data/` files. Non-technical maintainers can edit through Pages CMS or the GitHub web UI without local tooling.

**Rejected:** Plain static HTML (duplicated headers/menus across pages); client-side JS template injection (layout shift, breaks without JS); Eleventy/Astro (extra Node toolchain overhead).

---

### D-2 · 2026-11-22 · Separate content (`_data/`) from templates

**Decision:** Store all text, links, and media references in `_data/*.yml` files; keep HTML files strictly structural.

**Why:** Single source of truth for shared data (phone numbers, office hours, form URLs) and zero risk of content edits breaking page markup.

---

### D-3 · 2026-11-22 · Hot-link documents and unbuilt pages from `ofnhp.aft.org`

**Decision:** Link directly to live contract PDFs, forms, and legacy pages on `ofnhp.aft.org` rather than mirroring files in this repository.

**Why:** Prevents stale contract versions from circulating and keeps the repository lightweight.

**Trade-off:** Upstream URL changes on `ofnhp.aft.org` can create broken links.

---

### D-4 · 2026-11-22 · Native `<details>`/`<summary>` navigation

**Decision:** Build dropdown menus and the mobile drawer using HTML `<details>` and `<summary>`, enhanced lightly by `assets/js/site.js`.

**Why:** Accessible by default with keyboard and screen readers and fully functional if JavaScript fails or is disabled.

---

### D-5 · 2026-11-22 · Brand palette with accessible text shades

**Decision:** Pair OFNHP's official colors (`#E52B28`, `#58595B`, `#00AEEF`) with two darker shades (`#C42420` and `#2E2F31`) documented in `assets/css/site.css`.

**Why:** Standard OFNHP Red (`4.46:1` on white) and Cerulean (`2.5:1` on white) do not meet WCAG AA contrast for normal body text. `#C42420` provides accessible red link/label text, and Cerulean is restricted to non-text accents.

---

### D-6 · 2026-11-22 · CSS crop window for the main logo

**Decision:** Render the live `ofnhp.aft.org` logo file inside a fixed CSS crop container (`.logo-crop`) instead of hosting a modified logo file.

**Why:** Preserves D-3 (single source of truth) while trimming excessive transparent padding around the `1000×165` source image.

---

### D-7 · 2026-11-22 · Hand-curated homepage news (3 cards)

**Decision:** Display three manually curated news cards from `_data/home.yml` alongside an "All News →" link to `ofnhp.aft.org`.

**Why:** `ofnhp.aft.org` lacks a public feed, and manual summaries avoid the mid-sentence truncation seen on the legacy site.

---

### D-8 · 2026-11-27 · Public-domain Wikimedia Commons fallback images

**Decision:** Allow public-domain images hot-linked from `upload.wikimedia.org` when an `ofnhp.aft.org` news item has no accompanying photo.

**Why:** Prevents layout gaps in the three-card news grid. Alt text must describe the subject objectively (e.g., the courthouse building) rather than fabricating event captions. Narrows D-3.

---

### D-9 · 2026-11-28 · Pages CMS (`app.pagescms.org`) for content editing

**Decision:** Configure `.pages.yml` to manage `_data/*.yml` through Pages CMS.

**Why:** Provides form-based editing, commits plain YAML directly to GitHub without vendor lock-in, and lets non-technical editors sign in via email invite without a GitHub account.

**Rejected:** Decap/Sveltia CMS (requires separate OAuth proxy infrastructure); custom backend (adds server maintenance and hosting cost).

---

### D-10 · 2026-11-28 · Self-hosted web fonts

**Decision:** Bundle WOFF2 font files for Oswald, Bebas Neue, and Open Sans in `assets/fonts/` under the SIL Open Font License.

**Why:** Eliminates third-party requests to Google Fonts on page load.

---

### D-11 · 2026-11-28 · Normalize YAML schemas for CMS forms

**Decision:**
- Wrap top-level lists in named keys (`menus:` in `nav.yml`, `employers:` in `contracts.yml`).
- Represent vacant leadership seats as objects (`{ open: true }`) rather than bare strings.
- Split campaign badge text (`label`) from urgency styling (`urgent: true/false`).
- Generate leadership anchor IDs via Liquid `slugify` instead of manual `id` fields.

**Why:** Ensures uniform object shapes across every list item so Pages CMS renders predictable form fields.

---

### D-12 · 2026-11-28 · Click-to-load orientation video

**Decision:** Render the orientation video as a styled play trigger that injects `youtube-nocookie.com` only on click, falling back to a standard YouTube link when JS is disabled.

**Why:** Prevents YouTube embeds and thumbnails from loading third-party trackers on initial page load.

---

### D-13 · 2026-11-28 · Title Case rule for headings and navigation

**Decision:** Format page titles, section headings, card titles, news headlines, and menu items in Title Case (capitalizing all words except *a, an, the, and, or, for, to, of, in, on, at, by* unless first, last, after a colon, or opening a parenthesis), while preserving acronyms (`OFNHP`, `KSMC`, `AFT+`). Implemented in `tools/titlecase.py`.

**Why:** Enforces consistent typographic hierarchy across editorial and auto-generated calendar content.

---

### D-14 · 2026-11-28 · Extend Title Case to buttons and standalone links

**Decision:** Apply the D-13 Title Case rule to standalone buttons and action links (e.g., "Become a Member", "Choose Your Employer →"). Full sentences and inline prose links remain in sentence case.

**Why:** Eliminates case mismatches between buttons and navigation items pointing to the same destination. Supersedes the button-casing rule in D-13.

---

### D-15 · 2026-11-28 · Dual photo sources and focal-point framing

**Decision:** Support both direct file uploads (`photos/`) and external image URLs (`photo`), prioritizing uploads when both exist. Control responsive cropping via a 9-point `photo_position` selector with an optional `photo_focus` coordinate override (`X% Y%`), implemented in `_includes/photo-src.html` and `_includes/photo-pos.html`.

**Why:** A single image renders across wide desktop banners, tall mobile banners, card strips, and circular avatars; CSS `object-position` focal points prevent faces from being clipped without requiring multiple crops per image.

---

### D-16 · 2026-11-28 · Standalone `/photo-framer/` utility

**Decision:** Provide a client-side tool at `/photo-framer/` (excluded from navigation and search indexing) that previews images across all site aspect ratios, outputs focal-point coordinates, and resizes/crops local files before upload.

**Why:** Pages CMS lacks built-in focal-point previews and image resizing. Keeping the tool client-side avoids external services or server dependencies. `SHAPES` in `assets/js/photo-framer.js` must be kept in sync with frame dimensions in `assets/css/site.css`.

---

### D-17 · 2026-11-29 · Unit-first Contract Specialists directory

**Decision:** Structure `/contract-specialists/` around a "Find Your Contract Specialist" unit index at the top, followed by specialist cards ordered by bargaining unit. Store unit mailboxes (`cs...@ofnhp.org`) on each covered unit entry rather than on the person object.

**Why:** Members search by bargaining unit rather than staff name, and unit-based mailboxes stay attached to the unit when staff assignments change.

---

### D-18 · 2026-11-29 · Build-time Events Calendar via GitHub Actions

**Decision:** Run `tools/build_events.py` inside `.github/workflows/pages.yml` (on push, hourly cron, and manual dispatch) to fetch OFNHP's public Google Calendar ICS feed, expand recurring events 90 days ahead, normalize titles/Zoom links/locations, and output `_data/events.json` (gitignored) before Jekyll builds. Deploy via **GitHub Actions** rather than branch publishing.

**Why:** Avoids exposing API keys, prevents client-side requests to Google, works without JavaScript, and avoids automated bot commits cluttering Git history. `assets/js/events.js` filters out events that have already ended client-side and displays a staleness notice if all cached events are in the past.

---

### D-19 · 2026-11-29 · Task-oriented Union Staff directory

**Decision:** Group `/union-staff/` into three functional sections (*Internal Organizers*, *Communications and Politics*, *Operations*) preceded by quick-routing guidance, displaying direct phone numbers (with extension support) and email addresses. Support group-level default job titles (`role`) and omit placeholder initials when no photo is provided.

**Why:** Makes a 20-person directory scannable and avoids single-person sections.

---

### D-20 · 2026-11-29 · Optional regex patterns in `.pages.yml`

**Decision:** Wrap regex patterns on optional Pages CMS fields in `^(...)?$` (e.g., `^(https?://.*)?$`).

**Why:** Pages CMS validates `pattern` rules even when an optional string field is empty; omitting `(...)?$` unintentionally makes optional URL fields required.

---

### D-21 · 2026-11-30 · Contact Us page without map embeds or contact forms

**Decision:** Build `/contact/` using shared contact/office data from `_data/site.yml` and page-specific routing cards from `_data/contact.yml`, replacing embedded Google Maps iframes with external **Directions** links and omitting third-party web forms. Added `lede_from` support to `_layouts/page.html`.

**Why:** Eliminates third-party Google iframe tracking on page load, launches native mobile turn-by-turn navigation on tap, and avoids external form-handling dependencies.

---

### D-22 · 2026-11-30 · Offices are edited on the Contact Us page

**Decision:** Move `offices` from `_data/site.yml` to `_data/contact.yml` (**Contact Us page** in Pages CMS). Each office has `hours` (short; shown on the contact page and in the footer) and an optional `note` (longer scheduling instructions; contact page only). The footer now reads `site.data.contact.offices`.

**Why:** Editors look for office details on the Contact Us page, not in site settings. Splitting hours from the scheduling note keeps the footer short while allowing full instructions on the contact page. Offices still live in one file, so the footer and contact page cannot drift apart.

---

### D-23 · 2026-12-07 · News cards without a photo

**Decision:** A news card with no photo (no upload and no Image URL) shows a red OFNHP panel instead of an empty image box.

**Why:** Many ofnhp.aft.org stories have no image (e.g., the December 2026 Magnet story). A brand panel looks intentional; a broken image does not. Leave Alt text empty for these cards.

---

### D-24 · 2026-12-07 · Editor polish: grouped sidebar, plain labels, one phone field

**Decision:**
- Sidebar grouped: **Homepage**, then **Pages**, **People**, **Whole Site** (`type: group`). Each file has an icon (Hugeicons names checked against `@hugeicons/core-free-icons` 4.4.0, the version Pages CMS ships; groups themselves take no icon). Validated with Pages CMS's own `validateConfigurationSource`: no errors or warnings.
- `operations: false` on every file, so a data file can't be renamed or deleted from the editor.
- Labels in plain words ("Photo description", "Keep in view", "Small line above the headline"); help text uses Markdown, so the Photo Framer is a clickable link.
- `maxlength` on card text so an editor can't overflow a card; limits are set above every current value.
- Banner data moved from `site.yml` to `home.yml` (`hero`), so it's edited under **Homepage** where people look for it.
- `phone_link` removed. `_includes/tel.html` builds every tel: link from the number as written (handles "ext."), replacing three separate copies of that logic.
- **Update Site Now** action runs `pages.yml`; the workflow takes an optional `payload` input (required by Pages CMS actions, optional so GitHub's own Run workflow still works). The payload isn't used.
- Fixed: the news **Photo description** was required, which blocked saving any card without a photo.
- `tools/check_pages_config.py` now walks groups, and checks required fields, maxlengths, and patterns on empty values.

**Why:** Editors are volunteers using this a few times a month. Each change removes a way to get stuck or to break the site without noticing.


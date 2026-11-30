# Decision record

*Why the system is the way it is. Add new decisions at the bottom. Don't edit a past decision when it changes: add a new one that supersedes it, and mark the old one "Superseded by D-n".*

---

### D-1 · 2026-11-22 · Static site on GitHub Pages, built by Jekyll

**Decision:** Use GitHub Pages' built-in Jekyll, with no build step on anyone's computer.

**Why:** Free hosting; GitHub builds on every push; Jekyll gives shared templates (one header, footer and menu for every page) and data files, which plain HTML can't. The maintainers aren't developers, so "edit a file on GitHub, wait a minute" is the whole workflow.

**Rejected:** Plain HTML pages (header and menu copied into every page, so they drift); a JavaScript-injected header (breaks without JS, flashes on load); Eleventy or other generators (need Node and a GitHub Actions workflow, which is more to maintain for no gain at this size).

**Cost:** No double-click preview; local preview needs Ruby. Accepted.

### D-2 · 2026-11-22 · Content in `_data/`, layout in templates

**Decision:** Every word, link and photo address lives in a YAML file in `_data/`; page files hold layout only.

**Why:** Normalize data once: each fact has one home (the phone number is used in four places but written once). Editing content can't break layout.

### D-3 · 2026-11-22 · Hot-link photos, PDFs and unbuilt pages from ofnhp.aft.org

**Decision:** Don't copy assets into the repo; link to their live addresses.

**Why:** Requested by Joshua. One source of truth for documents (contracts especially, where a stale copy is worse than none). Keeps the repo small.

**Cost:** If ofnhp.aft.org renames or deletes a file, this site breaks silently (see BRIEF.md, Known limits).

### D-4 · 2026-11-22 · Menus built on `<details>`/`<summary>`

**Decision:** Dropdowns and the phone menu are native disclosure elements; JavaScript only adds "one open at a time" and Escape/outside-click closing.

**Why:** They work without script, with a keyboard and with screen readers, by default.

### D-5 · 2026-11-22 · Brand colors with two readability shades

**Decision:** Use the style guide's Local Colors, plus a darker red (#C42420) for small red text and a deep charcoal (#2E2F31) for headings and the footer. Cerulean never carries text on white.

**Why:** Measured contrast: white on OFNHP Red is 4.46:1 (WCAG needs 4.5:1 for normal text; red is used only behind large/bold type); Cerulean on white is 2.5:1. The shades are the same hues, not new colors.

### D-6 · 2026-11-22 · Logo shown through a crop window

**Decision:** Display the live logo file through a CSS crop (`.logo-crop`) instead of hosting a trimmed copy.

**Why:** The live file is 1000×165 with the mark in the middle third. Cropping by CSS keeps D-3 (single source) and shows the mark at its true proportions; `flex: none` stops the header from squeezing it.

### D-7 · 2026-11-22 · Homepage news is hand-curated (3 cards)

**Decision:** The homepage shows three hand-written news cards from `_data/home.yml`, plus "All news →" to the live site.

**Why:** No feed is available to read automatically (BRIEF.md, Known limits), and hand-written summaries end on a full sentence, which fixes the live site's mid-sentence truncation.

**Revisit if:** the live site gains an RSS/JSON feed, or news gets updated more often than someone will edit the file.

### D-8 · 2026-11-27 · Public-domain stock photos allowed when the live site has none

**Decision:** When a story on ofnhp.aft.org has no photo, the homepage may use a **public-domain** image from Wikimedia Commons, hot-linked from upload.wikimedia.org. First use: the Mark O. Hatfield U.S. Courthouse for the Kaiser injunction story.

**Why:** Requested by Joshua; a card without a photo breaks the news row. Public domain only: confirm the license on the file's Commons page and note it beside the photo in `_data/home.yml` (no attribution is legally required, but the note keeps the record).

**Narrows D-3** (hot-link from ofnhp.aft.org), which still applies to everything else.

**Watch:** The image describes a place, not an event. Its alt text says what the building is, never that something happened there unless the story says so.

### D-9 · 2026-11-28 · Pages CMS as the editor

**Decision:** Edit content through Pages CMS (hosted at app.pagescms.org), configured by `.pages.yml`.

**Why:** Forms instead of hand-edited YAML, which removes the most likely way an editor breaks the site. It is open source (MIT License), keeps content as plain files in this repo (so there's no lock-in), and invites editors by email without GitHub accounts.

**Rejected:** Sveltia/Decap CMS (needs a separate sign-in service for non-technical users; Sveltia was pre-1.0); a custom backend (ends free static hosting, adds security upkeep).

**Rules that follow:** every data key must have a field in `.pages.yml`; data files start with a named key, never a bare list (D-11).

### D-10 · 2026-11-28 · Fonts served from the repo

**Decision:** Bundle Oswald, Bebas Neue and Open Sans (latin subset, from @fontsource 5.3.0) in `assets/fonts/` instead of loading Google Fonts.

**Why:** One less outside service, and members' browsers no longer contact Google on every page. The SIL Open Font License allows bundling; license files ship alongside.

### D-11 · 2026-11-28 · Data shaped for forms

**Decision:**
- `nav.yml` and `contracts.yml` wrap their lists under `menus:` / `employers:`. The editor's docs confirm top-level lists only for JSON.
- Open leadership seats are `{ open: true }` instead of the word `open`, so every seat has one shape and the editor shows an "Open seat" checkbox.
- Campaigns use `label` (badge text) plus `urgent` (true/false) instead of a `status` that mixed meaning and wording.
- Leadership jump-link anchors are generated from employer names (`slugify`) instead of a hand-typed `id`.

**Why:** A form needs one consistent shape per field. Rendered output was checked identical before and after the reshape, apart from whitespace.

### D-12 · 2026-11-28 · Videos load only when clicked

**Decision:** The orientation video appears as a brand-colored "Play" button. Clicking it swaps in YouTube's privacy-enhanced player (youtube-nocookie.com). Without JavaScript it's a plain link to the video on YouTube.

**Why:** An embedded YouTube player contacts Google as soon as the page opens, even if nobody watches, which undoes D-10's reason for dropping Google Fonts. The button also skips YouTube's own thumbnail image, which comes from Google's servers too.

**Cost:** No video thumbnail. Accepted: the poster uses brand colors and says what the video is.

### D-13 · 2026-11-28 · Title Case for titles

**Decision:** Headings, card titles, news headlines, page titles, menu items and footer page links use Title Case: capitalize every word except *a, an, the, and, or, for, to, of, in, on, at, by*, unless it's the first or last word, opens a parenthesis, or follows a colon. Acronyms and brand spellings stay as written (OFNHP, KSMC, AFT+, PeaceHealth). Descriptions, buttons and "go" links stay in sentence case. Small labels, eyebrows and badges are shown in capitals by the design, so their case doesn't show.

**Why:** Chosen by Joshua. Menu items count as titles because they're page names.

**Tool:** the rule is written down in `tools/titlecase.py` (not part of the site build) with test cases; the editor's title fields carry it as help text.

### D-14 · 2026-11-28 · Title Case extends to buttons and standalone links

**Decision:** Buttons and standalone links ("Become a Member", "All News →", "Choose Your Employer →") use the same Title Case rule as titles. Only full sentences (summaries, descriptions, links inside a sentence) stay in sentence case. Web addresses, email addresses and numbers are left as written.

**Why:** Joshua spotted "Become a member" on a button next to "Become a Member" in the menu, two names for the same page. One rule ("if it stands alone, Title Case") is also easier for editors than separating titles from buttons.

**Supersedes the part of D-13** that kept buttons and "go" links in sentence case.

### D-15 · 2026-11-28 · Photos: upload or address; framing by "Keep in view"

**Decision:** Every photo spot (banner, news cards, headshots) takes an uploaded photo (saved into `photos/` by Pages CMS) **or** a photo address from anywhere. If both are filled, the upload wins. Framing uses a nine-choice "Keep in view" dropdown; an optional exact-percentages box (the old `photo_focus`) overrides it; with neither, the photo is centered.

**Why:** Editors need to use their own photos, not only ones already on ofnhp.aft.org (Joshua: "photos shouldn't only have to be uploaded"). A focal point instead of a fixed crop, because each photo shows in several shapes (wide banner on desktop, tall on phones, card strips, circles); one fixed crop would cut faces in another shape. Pages CMS has no cropping tool, so a dropdown of plain choices replaces guessing percentages.

**Design notes:** The address box keeps its old field name (`photo`), so existing data needed no migration, and the old `photo_focus` values (banner `70% 60%`, courthouse `center 35%`) keep working as the advanced override. The rules live in two small includes, `_includes/photo-src.html` and `_includes/photo-pos.html`, so every page applies them the same way.

**Narrows D-3:** uploaded photos are hosted by this site. Hot-linking still works for anything pasted by address.

**Cost:** the repo grows with uploads. Guarded by a size guideline in EDITING.md (about 2000 px wide), not by automation; add an image-shrinking workflow only if oversized uploads become a problem.

## D-16: Photo Framer, a preview-and-crop page instead of a crop tool inside the editor (2026-11-28)

**Decision:** a standalone page at `/photo-framer/` (hidden from menus and search engines) lets an editor load a photo (from their device or by address), click the spot that must stay visible, see live previews of every shape the photo appears in (banner wide/laptop/phone, news lead/side/phone, headshot circle), copy the resulting position into the editor, and download a resized copy. For headshots from the device it cuts a real square crop (with zoom) instead.

**Why:** Pages CMS has no image cropper and no preview of our frame shapes, and we can't add one to it. The site deliberately uses focal-point framing (D-15) instead of fixed crops because one photo shows in several shapes, so a classic crop tool would be the wrong tool anyway. A separate page is plain HTML/JS on our own site: no new service, no account, no upload, and it reuses the exact same CSS rule (object-fit + object-position) the real pages use, so the preview can't drift from reality. Headshots are the exception: they're always the same shape (a circle), so cutting a real square is simpler for everyone.

**Limits:** photos loaded by address can be framed but not resized or cropped, because browsers block reading pixels from another site (CORS). The frame shapes are copied into `assets/js/photo-framer.js` (`SHAPES`); **if you change a frame size in `site.css`, update `SHAPES` too**, or the previews will lie.

**Rejected:** forking Pages CMS to add a cropper (we'd own a fork forever); an external editor like Photopea/Canva (extra accounts, and no preview of our shapes); fixed crops per shape (several files per photo, and every editor would have to make them).

## D-17: Contract Specialists page, organized by bargaining unit (2026-11-29)

**Decision:** `/contract-specialists/` opens with a "Find Your Contract Specialist" list (bargaining unit → name, linking down to that person's card), then one card per specialist: units covered, short bio, a Call button and an Email button per unit. Order follows the units (RN inpatient, RN outpatient, Professionals, Techs, Lab, Dental), not the live page's order.

**Why:** members arrive knowing their unit, not the specialist's name, so the unit is the way in. The list is built from the same data as the cards, so they can't disagree.

**Email belongs to the unit, not the person.** The cs… mailboxes are named for units (cstech, csinpatientrn), and Kerri has two because she covers two units. Storing the address on the unit means a staffing change is "move the unit to the new person" and the address follows. It also gives Kerri two clearly labeled email buttons instead of one ambiguous one.

**Bios are shortened** from the live site to two or three sentences so the page stays scannable; Bernadette's links to her full live bio.

**Not covered:** non-Kaiser units have no specialist listed on the live site, so the page sends those members to the office number rather than guessing.

**Links:** Leadership and Find My Contract now point here. The menu and the homepage resources list still point at the live page until changed in the editor (they're data, and this update doesn't overwrite data files).

## D-18: Events Calendar built from the Google Calendar feed by a GitHub workflow (2026-11-29)

**Decision:** OFNHP keeps entering events in its public Google Calendar. A GitHub workflow (`.github/workflows/pages.yml`) runs `tools/build_events.py` before every build (each push, hourly, or by hand). It downloads the calendar's public feed, expands repeating events for the next 3 months, cleans them, and writes `_data/events.json`. Jekyll then builds `/events/` from that file like any other data. Because of this, the site is now published by the workflow (Settings → Pages → Source: **GitHub Actions**) instead of GitHub's built-in branch build.

**Why build-time, not in the visitor's browser:** a browser can't read Google's feed directly (Google blocks it), so the in-browser route needs the Calendar API, a Google Cloud account and a key to look after, and it sends every visitor to Google. Building it ahead of time needs no key or account, works with scripts off, loads instantly, and keeps visitors' requests on our site, the same privacy line as click-to-play video (D-12).

**Why a workflow that publishes, not one that commits the file:** GitHub's own docs say commits pushed by a workflow's built-in token don't trigger a Pages build. A committing bot would also add a commit to the history every few hours. Publishing straight from the workflow avoids both. `_data/events.json` is in `.gitignore`.

**Cleanup happens once, in the script** (normalize data once): Title Case via `tools/titlecase.py`, a category from title words (`CATEGORIES`), readable times ("6 – 7:30 PM"), repeat text ("Monthly, 3rd Thursday"), online / in person / both from the Location, a map link only for street addresses, the Zoom join link pulled out of Zoom's pasted invitation (old dates, meeting ID and passcode text dropped), and description HTML reduced to safe basics (paragraphs, lists, links).

**Failure behavior:**
- If Google doesn't answer, the script still writes the file with `"ok": false`. The page shows a Google Calendar link and the rest of the site still deploys.
- In the browser, `events.js` hides events that already ended today. If *every* event has ended (the hourly runs stopped, e.g. GitHub's 60-day pause), the page says the list may be out of date and links to Google.

**Trade-offs accepted:** changes show within about an hour, not instantly (GitHub sometimes runs scheduled jobs late); the site now depends on a workflow file and two Python packages (`tools/requirements.txt`, version-pinned to a major release).

**Open question for OFNHP:** several descriptions publish Zoom links that include the passcode, and the old Google embed already showed them. The new page shows the same links as a "Join on Zoom" button, so exposure is unchanged. The Executive Board's "email us for the link" approach is safer if zoombombing becomes a concern.

## D-19: Union Staff page, grouped by what members need (2026-11-29)

**Decision:** `/union-staff/` opens with two "who to ask" boxes (a problem at work → steward, then contract specialist; not sure → the office), then jump links and one card grid per group: Internal Organizers, Communications and Politics, Operations. Each card shows name, job title, and the phone and email as tappable links (a "Cell"/"Office" label, extensions dial correctly). Contract specialists are linked, not repeated.

**Why:** the live page is a flat list with no titles for organizers and four email links that open the wrong person's inbox. Members mostly need to know who to call first, so that comes first. Showing the actual number and address (not just "Call"/"Email" buttons, as on the Contract Specialists page) suits a 20-person directory: easy to scan, copy and save.

**Groups merged:** the live page's separate Communications and Political sections (one person each) became one group, and Leadership/Administrative plus Finance became Operations, so no section holds a single card.

**Group job title:** a group can set one job title ("Internal Organizer") used for anyone without their own, so it isn't typed twelve times.

**Worth adding:** a "Worksites or units covered" field exists for every person but is empty, because the live site doesn't say who organizes where. Filling it in would turn this page from a directory into "find your organizer."

**Photos:** optional, using the same photo fields as Leadership. No initials or placeholder circles (per Joshua, 2026-11-26).

## D-20: Optional fields with a format check must allow "empty" (2026-11-29)

**Problem:** Pages CMS applies a field's `pattern` even when the box is empty. So `regex: "^https?://"` on the optional photo address made every photo mandatory (found on Union Staff, where nobody has a photo).

**Rule:** a pattern on an optional field wraps the check in `(…)?` and ends with `$`, e.g. `^(https?://.*)?$`, which means "empty, or starts with https://". Applied to the photo address, the orientation step link and the benefits "full article" link. Required fields (e.g. the YouTube video ID, the `link` component) keep their strict patterns.

## D-21: Contact Us page with no embedded maps and no form (2026-11-30)

**Decision:** `/contact/` shows big Call / Email tiles (fax beside them), four "Who to Contact" routes (problem at work, a staff member, elected leaders, joining), the three offices with a **Directions** link each, and social links. Every detail comes from `_data/site.yml`, the same data as the header and footer, so there is one place to change a phone number.

**Why no map embeds:** the live page embeds three Google maps, which load Google on every visit. A Directions link opens Google Maps only when tapped (same privacy line as D-12), and it opens the phone's maps app with turn-by-turn directions, which an embed doesn't.

**Why no contact form:** the site has no server to receive one. A form would need a third-party service and someone to watch it; the office email already does that job.

**Editable in two places (by design):** the page's own words (intro, Who to Contact boxes, an optional offices note) are in `_data/contact.yml` ("Contact Us page" in the editor). Phone, email, fax, offices and social stay in `_data/site.yml` ("Banner & contact info") because the header and footer show them too; copying them would let the two drift apart. To make the intro editable, `_layouts/page.html` gained `lede_from:`: a page can take its intro from a data file's `intro` field, with the front-matter `lede` as fallback. Other pages can use it the same way.

**Fixed from the live page:** blank Tigard office hours, and an "email the staff member" line that linked to a page instead of an email (now the office's appointment note, with Union Staff one click away under Who to Contact).


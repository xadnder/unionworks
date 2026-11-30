# Project brief: OFNHP website prototype

*What this system is. Expected to go stale; update it when the system changes. How we work is governed by the charter (CHARTER.md, Order of the Azure Button), not by this file. Where they disagree on WHAT, DECISIONS.md wins.*

Last updated: 2026-11-28

## Purpose

Prove out a member-first website for OFNHP (AFT Local 5017, ~7,000 nurses and health professionals in Oregon and SW Washington) while the real site stays on AFT's StateWeb platform at ofnhp.aft.org.

Members come to the site for four jobs: **find my contract, report unsafe staffing, find my steward, file a grievance.** Everything on the homepage is arranged around getting them to those in one tap, on a phone, at the end of a shift.

## Scope

**Rebuilt here:** the homepage, `/staffing/` (Report Unsafe Staffing), `/contracts/` (Find My Contract), `/leadership/` (Leadership), `/orientation/` (New Employee Orientation), `/benefits/` (Member Benefits) `/contract-specialists/` (Contract Specialists), `/union-staff/` (Union Staff), `/contact/` (Contact Us) and `/events/` (Events Calendar, rebuilt hourly from OFNHP's public Google Calendar, D-18).

**Not rebuilt (linked to the live site):** every other page, every photo, every PDF, the grievance form, the steward roster, membership signup, news articles.

## How it fits together

```
GitHub repo ──push──▶ GitHub Pages runs Jekyll ──▶ static site at <user>.github.io/<repo>/
                                                     │
  Pages CMS ──saves──▶ _data/*.yml (words, links) ──┤  templates read the data;
            _layouts + _includes (frames) ───────────┤  pages hold layout only
            assets/ (css, js) ───────────────────────┘
                                                     │
                     photos, PDFs, other pages ◀─────┘  hot-linked from ofnhp.aft.org
```

- **Editing happens in Pages CMS** (app.pagescms.org, MIT-licensed). `.pages.yml` turns each `_data` file into a form; editors can be invited by email without a GitHub account. See EDITING.md.
- **Content lives in `_data/`.** Pages contain layout only, so an editor changes words without touching HTML. Each fact (phone number, a form's address, an employer's page) exists in exactly one place.
- **One header, one footer, one menu** (`_includes/`), used by every page. The menu is built from `_data/nav.yml` and placed twice (desktop bar and phone menu) by the template, so the two can't drift apart.
- **Menus work with no JavaScript** (`<details>`/`<summary>`). `assets/js/site.js` adds only conveniences.
- **Links:** our own pages are written `/staffing/` in the data, and `_includes/href.html` adds the baseurl. Outside links (`https://…`) pass through untouched.

## Hosting and dependencies

- **Hosting:** GitHub Pages (free, proprietary). Domain: itsmyunion.org (prototype, not the official site).
- **Editor:** Pages CMS hosted app (MIT-licensed code; hosted service run by its maintainers).
- **Fonts:** served from this repo (`assets/fonts/`, SIL Open Font License). No Google Fonts.
- **Images:** either uploaded through the editor into `photos/` (served by this site) or hot-linked by address, from ofnhp.aft.org or elsewhere, including public-domain images from Wikimedia Commons (D-8, D-15). Editors frame and resize them with the Photo Framer page, `/photo-framer/` (D-16).

## Brand

OFNHP style guide, Local Colors: OFNHP Red #E52B28, Charcoal #58595B, White, Cerulean #00AEEF. Fonts: Oswald (headings), Bebas Neue (short labels, sparingly), Open Sans (body); Kaushan Script unused (reserved for quotations). Two readability shades (#C42420, #2E2F31) are documented at the top of `assets/css/site.css`.

## Known limits (what this system cannot see)

- **News is typed by hand.** The homepage cards don't update when ofnhp.aft.org posts news. The live site has no feed this static site can read, and browsers block a page on github.io from reading another site's pages directly.
- **Hot-linked assets can break silently.** If someone deletes or renames a photo or PDF on ofnhp.aft.org, this site shows a broken image or dead link, and nothing here will notice.
- **The staffing rule for Kaiser inpatient Techs, Lab Pros and Pros is unconfirmed.** `_data/staffing.yml` copies the live page's 2024 notice (they use ADO). Confirm before anyone relies on it.
- **Saving in the editor strips `#` comments from data files.** Guidance for editors lives in `.pages.yml` descriptions; reasoning lives in DECISIONS.md.
- **The Pages CMS config is checked mechanically, not in the live editor.** Every data key maps to a field and every value passes its field's rules (checked 2026-11-28). It hasn't been opened in app.pagescms.org yet, and nested lists (leadership: employer → worksite → unit → vice chairs) are the part most likely to need adjustment.
- **Photo uploads are untested in the live editor.** The upload box, the "Keep in view" dropdown and the photo rules were checked by building pages with test data for every combination (2026-11-28), not by uploading through app.pagescms.org. The leadership headshot fields are reused building blocks nested inside another building block; the docs say nesting works, but this exact arrangement hasn't been opened in the editor.
- **Not tested with a real Jekyll build before the first push.** The templates were rendered with LiquidJS in Jekyll-compatible mode and checked at desktop and phone widths. The first GitHub Pages build is the real test; check the Actions tab.
- **Not the live site.** Members don't know this exists. It is a prototype and a reference for the StateWeb version (see the StateWeb kit and setup guide from 2026-11-22).

## Related work

- StateWeb kit (CSS + sidebar blocks + ADO page body) that brings the same design to ofnhp.aft.org itself, with a setup guide for the communications person.
- Usability & aesthetics review of ofnhp.aft.org (2026-11-22), which motivated this.

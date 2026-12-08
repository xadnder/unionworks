# Editing Guide

Site content is managed through **Pages CMS** (`app.pagescms.org`), which turns the data files in `_data/` into web forms. No coding or Git knowledge is required for day-to-day updates.

Saving a form commits the change to GitHub and triggers a site rebuild. Updates appear on the live site in about **1 minute**.

## Initial Setup

1. Go to **app.pagescms.org** and sign in with GitHub.
2. Install the **Pages CMS GitHub App** on the account owning this repository and grant access to this repository.
3. Open the repository in Pages CMS to load the configuration from `.pages.yml`.
4. Invite content editors by email under **Collaborators** in Pages CMS (invited editors do not need GitHub accounts).
5. Make a small test edit, save, and verify that the workflow in the repository's **Actions** tab completes with a green check.

## Routine Editing

1. Sign in at **app.pagescms.org** and select the OFNHP repository.
2. Choose a section from the left sidebar.
3. Expand list items (campaigns, news cards, leaders) to edit them, drag rows to reorder, or use the add/delete controls.
4. Click **Save** and wait about one minute before refreshing the live site.

### Content Locations

The sidebar is grouped: **Homepage** on its own, then **Pages**, **People** and **Whole Site**.

| To Update | Section in Pages CMS |
|---|---|
| Banner headline, sentence and photo | **Homepage → Banner (top of the homepage)** |
| Campaign cards | **Homepage → Campaign cards** |
| Homepage news cards | **Homepage → News cards** |
| The four big buttons under the banner | **Homepage → Four main buttons** |
| Contact Us intro, Who to Contact boxes, offices (addresses, hours, scheduling notes) | **Pages → Contact Us** |
| Member benefits cards | **Pages → Member Benefits** |
| New employee orientation steps, video, and documents | **Pages → New Employee Orientation** |
| Unsafe staffing form routing | **Pages → Staffing Forms** |
| Employer contract links | **Pages → Contracts** |
| Executive officers, unit chairs, vice chairs, open seats | **People → Leadership** |
| Contract specialists, covered units, unit emails, bios | **People → Contract Specialists** |
| Union staff directory | **People → Union Staff** |
| Top menus and footer About links | **Whole Site → Menus** |
| Main phone, email, fax, social links | **Whole Site → Site Settings & Contact Info** |

**Update Site Now** (sidebar button) rebuilds the site immediately, which also pulls in Google Calendar changes. Saving already rebuilds, so it's only needed for calendar edits.

**Phone numbers:** type them as people should see them. Every Call link is worked out from that, extensions included; there is no separate "link" copy to keep in step.

### Editorial Guidelines

- **Title Case:** Use Title Case for headings, card titles, news headlines, menu items, and standalone buttons/links (e.g., *"Choose Your Employer →"*). Capitalize all words except *a, an, the, and, or, for, to, of, in, on, at, by* unless first, last, or after a colon. Keep acronyms (`OFNHP`, `KSMC`) as written. Keep full sentences and descriptions in sentence case.
- **News cards:** Maintain 3 cards ordered newest first. Write concise 2–3 sentence summaries ending on a complete sentence.
- **Urgent campaigns:** Reserve the **Urgent** toggle for time-sensitive member actions such as contract votes or filing deadlines.
- **Leadership seats:** Each unit lists one **Chair** followed by **Vice chairs**. To list a vacancy, tick **This seat is open** and leave **Name** blank; the seat automatically moves to the Open Seats section.
- **Links:** Internal links must start with `/` (e.g., `/staffing/`). External links must start with `https://`.

## Photos & Framing

Photos can be added in two ways (if both are filled, the uploaded file takes precedence):
1. **Upload a photo:** Upload an image file directly into the repository's `photos/` folder.
2. **…or paste a photo's web address:** Paste a direct image address (e.g., right-click an image on `ofnhp.aft.org` → *Copy image address*).

### Recommended Dimensions

Resize large smartphone photos before uploading to keep mobile page loads fast:
- **Homepage banner:** ~2000 px wide
- **News cards:** ~1200 px wide
- **Headshots:** ~600 × 600 px square

### Focal Point Framing

Because images adapt across desktop banners, mobile screens, cards, and circular avatars, the site uses CSS focal points rather than fixed crops:
- Use the **Keep in view** dropdown (*Center*, *Top*, *Right*, etc.) to keep faces or key subjects visible.
- Use **Exact position (optional)** (`X% Y%`, e.g., `62% 30%`) when finer adjustment is needed.
- Always fill in **Photo description** with a clear description of what is in the photo.

### Using the Photo Framer (`/photo-framer/`)

Bookmark `itsmyunion.org/photo-framer/` (hidden from public navigation) to preview and resize images before uploading:
1. Load an image from your device or paste an image URL.
2. Select the target slot (*Homepage Banner*, *News Card*, or *Headshot*).
3. Click the subject that must remain in frame to preview desktop and mobile crops simultaneously.
4. Copy the generated coordinates into **Exact position (optional)** (or pick the suggested **Keep in view** choice).
5. For local files, click **Download** to save an optimized copy, then upload that file in Pages CMS. *(Headshots are cropped to a square automatically and need no focal-point coordinates.)*

Remove unused images periodically from the **Media** section in Pages CMS.

## Events Calendar

Events are synced automatically from OFNHP's public Google Calendar ("Events Calendar") every hour—do not edit them in Pages CMS.

- **Titles:** Automatically converted to Title Case on build.
- **Locations:** Street addresses generate a **Map** button. Prefix virtual meetings with `Virtual` or `Zoom` (or `Virtual / Room Name` for hybrid events).
- **Zoom links:** Paste standard Zoom invitations into the calendar event description; the build script extracts the join URL for a **Join on Zoom** button and strips boilerplate dial-in text.
- **Category filters:** Events are categorized automatically by title keywords (*Steward Council*, *Labor Council*, *Membership Meeting*, *Committee* / *Executive Board* / *E-Board* / *PEAC*). Events without those keywords appear under **Events & Actions** and populate the **Coming Up** spotlight.

To trigger an immediate sync outside the hourly schedule, open **Actions → Build and deploy site → Run workflow** on GitHub. *(Note: GitHub pauses scheduled workflows if a repository has no commits for 60 days; re-enable it from the Actions tab if the calendar displays an out-of-date warning.)*

## Troubleshooting

- **Changes not visible yet:** Wait 60 seconds for GitHub Actions to finish deploying, then hard-refresh (`Ctrl+Shift+R` or `Cmd+Shift+R`).
- **Build failed:** Check the **Actions** tab on GitHub for error details. The live site continues serving the previous successful build until the issue is fixed.
- **Revert a change:** Every save creates a Git commit and can be rolled back in GitHub repository history.

## Maintainer Notes

- Every key present in `_data/*.yml` must have a matching field definition in `.pages.yml`, or saving in Pages CMS will omit the unmapped key.
- Pages CMS strips `#` comments from YAML files on save; keep editor guidance inside `.pages.yml` `description` fields.
- Keep **Settings → Pages → Source** set to **GitHub Actions** so `tools/build_events.py` generates `_data/events.json` prior to each Jekyll build.

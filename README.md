# OFNHP Website

A member-first static website for OFNHP (AFT Local 5017), built with Jekyll and hosted on GitHub Pages.

Photos, documents, and legacy pages remain hosted on **ofnhp.aft.org**. This repository provides the redesigned core pages: homepage, Report Unsafe Staffing, Find My Contract, Leadership, Contract Specialists, Union Staff, New Employee Orientation, Member Benefits, Events Calendar, and Contact Us.

- **Editing content:** [EDITING.md](EDITING.md) (via Pages CMS)
- **System overview:** [BRIEF.md](BRIEF.md)
- **Architecture decisions:** [DECISIONS.md](DECISIONS.md)

## Initial Setup

1. **Push files to GitHub.** Upload the repository contents (`_data`, `_includes`, `_layouts`, `assets`, `.github`, `.pages.yml`, `_config.yml`, and page directories) to the root of your repository.
2. **Set `baseurl` in `_config.yml`.** Update `baseurl` to match your repository path (e.g., `baseurl: "/unionworks"`), or `""` when using a custom domain.
3. **Configure GitHub Pages.** Go to **Settings → Pages** and set **Source** to **GitHub Actions** so `.github/workflows/pages.yml` builds the Events Calendar feed before deploying.
4. **Verify deployment.** Check the **Actions** tab for a completed build and open the live site URL.

## Updating Content

Content is managed through **Pages CMS** (`app.pagescms.org`), configured by `.pages.yml`. See [EDITING.md](EDITING.md) for editor instructions.

All site copy and structured lists live in `_data/` rather than HTML templates:

| Content Area | Data File |
|---|---|
| Homepage banner | `_data/home.yml` (`hero`) |
| Phone, email, fax, social links | `_data/site.yml` |
| Homepage task buttons, campaigns, news, resources | `_data/home.yml` |
| Unsafe staffing form routing by workplace | `_data/staffing.yml` |
| Employer contract links | `_data/contracts.yml` |
| Navigation menus | `_data/nav.yml` |
| Executive officers and bargaining unit leaders | `_data/leadership.yml` |
| Contract specialists and unit assignments | `_data/contract_specialists.yml` |
| Union staff directory | `_data/staff.yml` |
| Contact Us intro, routing cards, offices (also used by the footer) | `_data/contact.yml` |
| New employee orientation steps, video, and documents | `_data/orientation.yml` |
| Member benefits | `_data/benefits.yml` |
| Events Calendar | Google Calendar feed (compiled at build time into `_data/events.json` via `tools/build_events.py`) |

### Key Project Files

- `.pages.yml` — Pages CMS schema and form configuration
- `.github/workflows/pages.yml` — Hourly and push-triggered GitHub Pages build workflow
- `assets/css/site.css` — Site styles and brand design tokens
- `assets/fonts/` — Self-hosted OFL-licensed brand fonts (`Oswald`, `Bebas Neue`, `Open Sans`)
- `assets/js/` — Progressive enhancement scripts (`site.js`, `events.js`, `photo-framer.js`)
- `photo-framer/` — Focal-point preview and image resize utility for editors
- `tools/` — Build and validation scripts (`build_events.py`, `check_pages_config.py`, `titlecase.py`)

### YAML Conventions

- Use spaces for indentation, never tabs.
- Wrap strings containing colons or special characters in double quotes.
- Every data file must start with a top-level named key (`menus:`, `employers:`, `campaigns:`) rather than a bare list so Pages CMS can parse it.
- Saving a file in Pages CMS strips `#` comments from `_data/*.yml`. Keep field guidance in `.pages.yml` descriptions.

## Local Preview

Requires Ruby 3.x and Bundler/Jekyll:

```bash
gem install jekyll
jekyll serve --baseurl ""

# Editing the OFNHP site

You can change the homepage, staffing forms, contracts list, leadership page, menu and contact info through **Pages CMS**, a free editing screen with labeled boxes. No code, and no GitHub account needed for editors.

Every **Save** goes live about **one minute** later.

---

## One-time setup (Joshua, about 10 minutes)

1. Go to **app.pagescms.org** and **sign in with GitHub**.
2. When asked, **install the Pages CMS GitHub App** on the account that owns this repo, and give it access to this repository only.
3. Open the repository. Pages CMS finds the `.pages.yml` file in the repo and shows the editing menu: Homepage, Staffing forms, Contracts, Leadership, Banner & contact info, Main menu.
4. **Invite editors by email** from the repository's **Collaborators** settings in Pages CMS. Invited editors don't need a GitHub account. (If the option isn't where you expect, see pagescms.org/docs/configuration/collaborators/.)
5. Make one small test edit, such as a word in a campaign card. Then check the repo's **Actions** tab for a green check, and look at the live site.

---

## Everyday editing

1. Open **app.pagescms.org**, sign in, and open the OFNHP site.
2. Pick a section from the menu on the left.
3. Lists (campaigns, news, leaders) show as collapsed rows. Click a row to open it, drag rows to reorder them, and use the add and delete buttons to add or remove one.
4. Click **Save**. Wait a minute, then refresh the site.

### What lives where

| To change… | Open |
|---|---|
| Campaign cards (add, retire, "urgent") | **Homepage → Active campaigns** |
| The three news cards | **Homepage → News cards** |
| Banner headline, photo | **Banner & contact info → Homepage banner** |
| Which form each workplace uses for staffing reports | **Staffing forms** |
| Employers on Find My Contract | **Contracts** |
| Officers, chairs, vice chairs, open seats | **Leadership** |
| Orientation steps, video, documents | **New employee orientation** |
| Member benefits cards | **Member benefits** |
| Phone, email, offices, social links | **Banner & contact info** |
| The menu at the top of every page | **Main menu** |

### House rules

- **Anything that stands alone uses Title Case:** headings, card titles, news headlines, menu items, buttons and link wording ("Choose Your Employer →"). Capitalize every word except *a, an, the, and, or, for, to, of, in, on, at, by*, unless it's the first or last word: "Benefits Come With Membership", "Stronger Together, Safer for Patients". Keep acronyms and web addresses as they are (OFNHP, KSMC, ofnhp.aft.org). **Full sentences stay in sentence case:** summaries, descriptions, and links inside a sentence.

- **News:** keep three cards, newest first. Write the summary yourself and end on a full sentence.
- **Photos:** paste the photo's address from ofnhp.aft.org (right-click the photo, then *Copy image address*). Always fill in the photo description: say what's in the picture, not the file name.
- **Urgent campaigns:** only for something members must act on now, like a vote or a deadline. If everything is urgent, nothing stands out.
- **Leadership:** each bargaining unit has one **Chair** and any number of **Vice chairs**; the page always shows the chair first. For an empty seat, tick **Open seat** and leave the name blank. It moves to the "Open seats" box automatically.
- **Links:** start with `https://`, or with `/` for a page on this site (`/staffing/`). The box won't save anything else.

### If something looks wrong

- **The change didn't appear:** wait another minute, then hard-refresh (Ctrl+Shift+R, or Cmd+Shift+R on a Mac).
- **The site didn't update at all:** the build may have failed. The repo's **Actions** tab shows a red ✗ and the reason, and the live site keeps the last good version. Undo your last change in Pages CMS, or ask Joshua.
- **Undo:** every save is recorded in GitHub's history, so nothing is ever lost.

---

## For whoever maintains this later

- The forms are defined in `.pages.yml`. **Every key in a `_data/*.yml` file must have a field there**, or saving through the editor may drop it. If you add a key to a data file, add its field too.
- Saving through the editor **rewrites the YAML file and removes `#` comments** in it. The editor-facing guidance lives in the `description:` lines in `.pages.yml`; the reasoning lives in `DECISIONS.md` and `BRIEF.md`.
- Pages CMS is open source (MIT License). The hosted app at app.pagescms.org is the easy option; it can also be self-hosted.

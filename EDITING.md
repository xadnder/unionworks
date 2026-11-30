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
| Contract specialists: who covers which unit, phones, unit emails, bios | **Contract specialists** |
| Union staff: organizers, communications, operations | **Union staff** |
| Contact Us page: intro, 'Who to Contact' boxes, offices note | **Contact Us page** (phone, email, fax, offices, social are in **Banner & contact info**) |
| Orientation steps, video, documents | **New employee orientation** |
| Member benefits cards | **Member benefits** |
| Phone, email, offices, social links | **Banner & contact info** |
| The menu at the top of every page | **Main menu** |

### House rules

- **Anything that stands alone uses Title Case:** headings, card titles, news headlines, menu items, buttons and link wording ("Choose Your Employer →"). Capitalize every word except *a, an, the, and, or, for, to, of, in, on, at, by*, unless it's the first or last word: "Benefits Come With Membership", "Stronger Together, Safer for Patients". Keep acronyms and web addresses as they are (OFNHP, KSMC, ofnhp.aft.org). **Full sentences stay in sentence case:** summaries, descriptions, and links inside a sentence.

- **News:** keep three cards, newest first. Write the summary yourself and end on a full sentence.
- **Photos:** see *Photos* below. Always fill in the photo description: say what's in the picture, not the file name.
- **Urgent campaigns:** only for something members must act on now, like a vote or a deadline. If everything is urgent, nothing stands out.
- **Leadership:** each bargaining unit has one **Chair** and any number of **Vice chairs**; the page always shows the chair first. For an empty seat, tick **Open seat** and leave the name blank. It moves to the "Open seats" box automatically.
- **Links:** start with `https://`, or with `/` for a page on this site (`/staffing/`). The box won't save anything else.

### Photos

Photos appear in the **homepage banner**, the **news cards**, and as optional **headshots** on the Leadership page.

**Adding a photo: two ways** (if both are filled, the upload is used):
1. **Upload a photo:** click the upload box and choose a file from your computer or phone, or pick one uploaded before. Uploads are saved into the site's `photos/` folder.
2. **…or paste a photo address:** any image on the web. On ofnhp.aft.org, right-click the photo → *Copy image address*.

**Size before uploading:** photos straight off a phone are often 4–8 MB and make the page slow on phones. Shrink them first: about **2000 px wide** for the banner, **1200 px** for news, **600 px square** for headshots. The easiest way is the Photo Framer (below), which does it for you. (Or by hand: Mac, open in Preview → *Tools → Adjust Size*; Windows, open in Photos → *… → Resize image*.)

**Framing ("Keep in view"):** the site doesn't cut a fixed crop, because the same photo shows in different shapes:

| Where | On a computer | On a phone |
|---|---|---|
| Homepage banner | a wide strip | a tall slice |
| News cards | a short wide strip | a 16:10 rectangle |
| Headshots | a circle | a circle |

So you choose **which part must stay visible**, and the site keeps it in view in every shape. Pick from **Keep in view**: Center suits most photos; choose *Top* for faces near the top, *Right* if the action is on the right, and so on. After saving, check the page **on a computer and on a phone**.

**Exact position (advanced):** if none of the nine choices is quite right, type two percentages: first left→right, then top→bottom. `50% 50%` is the center, `70% 60%` is a bit right of center and a bit low. Leave it blank to use the dropdown; when filled, it overrides the dropdown.

**The Photo Framer: itsmyunion.org/photo-framer/** (not in the menu; bookmark it). Use it whenever you're not sure how a photo will crop:

1. **Choose the photo:** pick one from your device, or paste its address.
2. **Say what it's for:** Homepage Banner, News Card, or Headshot.
3. **Click the most important spot** (a face, a sign). The previews show the photo in every shape it will appear in, on a computer and on a phone.
4. **Copy the position** it gives you (e.g. `62% 30%`) into **Exact position (advanced, optional)** in the editor. It also tells you the closest **Keep in view** choice if you'd rather use the dropdown.
5. **For photos from your device, click Download** to get a copy shrunk to the right size, then upload that copy in the editor.

**Headshots** work a little differently: the Framer cuts a square around the face (use the zoom slider to get closer) and downloads it ready to upload. A cut photo needs no position, so leave the position boxes empty.

**Photos pasted by address** can be framed and previewed, but not downloaded: browsers won't let one website copy pixels from another. Nothing you put into the Framer leaves your device.

**Old uploads** stay in `photos/` even after you stop using them. Delete unused ones now and then from the Media section of Pages CMS.

### Events Calendar

**Events are not edited here.** Add, change or cancel them in OFNHP's Google Calendar ("Events Calendar") the same way as always. The website picks up changes within about an hour.

To make events look their best on the site:
- **Title:** the event's name. The site puts it in Title Case for you. (Spelling it can't fix: "Social Justice Committe" shows as written.)
- **Location:** a street address gets a **Map** button. Start with "Virtual" or "Zoom" for online meetings; "Virtual/ room name" shows as *Online or in person*.
- **Zoom link:** paste Zoom's invitation into the description as usual. The site pulls out the join link for a **Join on Zoom** button and hides the rest of the invitation text.
- **Which filter it lands in** comes from words in the title: *Steward Council*, *Labor Council*, *Membership Meeting*, *Committee* / *Executive Board* / *E-Board* / *PEAC*. Anything else is **Events & Actions**, and the next few of those are spotlighted at the top of the page as **Coming Up**. So give rallies, trainings and celebrations a title without those words.

**Need it to update right now?** On GitHub: **Actions** tab → **Build and deploy site** → **Run workflow**.

**The page says "This list may be out of date":** the hourly update has stopped. GitHub pauses it when the repo has gone 60 days without changes. Go to **Actions** → **Build and deploy site** and click **Enable workflow** if you see it, then **Run workflow**.

### If something looks wrong

- **The change didn't appear:** wait another minute, then hard-refresh (Ctrl+Shift+R, or Cmd+Shift+R on a Mac).
- **The site didn't update at all:** the build may have failed. The repo's **Actions** tab shows a red ✗ and the reason, and the live site keeps the last good version. Undo your last change in Pages CMS, or ask Joshua.
- **Undo:** every save is recorded in GitHub's history, so nothing is ever lost.

---

## For whoever maintains this later

- The forms are defined in `.pages.yml`. **Every key in a `_data/*.yml` file must have a field there**, or saving through the editor may drop it. If you add a key to a data file, add its field too.
- Saving through the editor **rewrites the YAML file and removes `#` comments** in it. The editor-facing guidance lives in the `description:` lines in `.pages.yml`; the reasoning lives in `DECISIONS.md` and `BRIEF.md`.
- **The site is built by a workflow** (`.github/workflows/pages.yml`), not GitHub's built-in branch build, because the Events Calendar has to be downloaded before each build. Settings → Pages → Source must stay on **GitHub Actions**. `_data/events.json` is made by `tools/build_events.py` on every build; don't edit it, and it isn't in the editor.
- Pages CMS is open source (MIT License). The hosted app at app.pagescms.org is the easy option; it can also be self-hosted.

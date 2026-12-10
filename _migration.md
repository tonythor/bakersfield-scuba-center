# Website notes: bakersfieldscubacenter.com

The shop's website: what's left to do, how GitHub is set up, and everything done so far.

- [To do](#to-do): open items, at the top
- [GitHub and Pages settings](#github-and-pages-settings): the correct settings, for reference
- [Done](#done): everything finished, newest first

When something gets done, delete it from **To do** and add a line under **Done**.
This file is in the public GitHub repository but **not** on the website (files starting with `_` are never
published). Keep anything private out of it.

---

## To do

### Needed from the shop
- [ ] **Owner access to the Google listing** (business.google.com). The shop seems to have one, with about
      70 reviews averaging 4.8 (seen through review sites, not checked inside Google).
- [ ] **Google "Ask for reviews" link**, found in the Google listing. It's for "Review us on Google" buttons on the site.
- [ ] **Instagram, Yelp or other pages**, if any. Facebook is already linked.
- [ ] **Next classes and trips added to the Google Calendar** (bakersfieldscuba at gmail dot com). Nothing is
      scheduled after Nov 6, 2026, so the home-page calendar is empty.
- [ ] **Prices**, even "starting at" prices. People search "scuba certification cost Bakersfield".
- [ ] **Before cancelling GoDaddy:** copy any upcoming events out of the GoDaddy calendar, and export any
      contacts or form messages in the GoDaddy dashboard.

### Double check with Peggy and Steve
- [ ] **Business name and hours.** Other directories list the shop as **"Bakersfield SCUBA"** with hours
      **Mon–Fri 9–6, closed weekends**. The website says **"Bakersfield Scuba Center"**, **Tue–Fri 12–6, other days by
      appointment**. Which is right? Google ranks shops higher when name, address, phone and hours match
      everywhere, so the Google listing should be updated to match too.
- [ ] **Founding year.** The logo says "Est. 2011", but the old home page said "almost 2 decades".
- [ ] **Nearby towns students come from.** The site tells Google the shop serves Oildale, Shafter, Delano,
      Tehachapi, Taft, Arvin and Wasco. Trim or add.
- [ ] **New course page wording.** The DSMB page says the shop sells DSMBs and reels. The Dry Suit page says "talk to
      us about suit options for training". Is that accurate?
- [ ] **Course prerequisites.** All were checked against the PADI Instructor Manual 2026 (see Done).
      Skim the list for anything the shop does differently.
- [ ] **Anyone or anything else out of date?** Elaina Garcia and the Multilevel Diver course were removed.
- [ ] **Public calendar.** Everything on the shop's Google Calendar shows on the website, so keep
      personal appointments off it.

### Finish the move
- [ ] **Account safety checks** (can't be checked from here): two-factor sign-in on GitHub and GoDaddy, and
      auto-renew plus domain lock on at GoDaddy. See [Account and domain safety](#account-and-domain-safety).
- [ ] **Search Console:** make sure `sitemap.xml` is submitted (Sitemaps → add `sitemap.xml`), then check
      back in a week for errors under *Pages*.
- [ ] **Search Console, after the clean-links change is live:** open *Pages → Alternate page with proper
      canonical tag → Validate fix*. Then use *URL inspection* on the clean address of a few key pages
      (e.g. `https://bakersfieldscubacenter.com/padi-open-water-course`) and click *Request indexing*.
      That report listing `.html` addresses is not an error in itself; it should shrink over a few weeks.
- [ ] **Bing Webmaster Tools** (optional): sign in and import the site from Search Console.
- [ ] **Google Analytics:** after the Tag Manager change is live, open Analytics → *Reports → Realtime*, visit
      the site on your phone, and confirm the visit shows up.
- [ ] **Update the website link** on the Google listing, Facebook, the PADI Dive Shop Locator and Yelp to
      `https://bakersfieldscubacenter.com`, with the same name, phone and hours everywhere.
- [ ] **Cancel GoDaddy Website Builder** on or after **2026-12-17** (two weeks after going live), once the
      GoDaddy events and contacts are saved. Cancel **Website Builder only**; keep the domain.

### Website ideas (next rounds)
- [ ] Track **phone-number taps** and **Sign up** button clicks as key events in Google Analytics (set up
      inside Tag Manager), so we can see which pages bring in customers.
- [ ] "Review us on Google" buttons (needs the review link).
- [ ] Contact form that sends directly instead of opening the visitor's email app (free Formspree link in `js/main.js`).
- [ ] Publish upcoming classes as text Google can read, with event data for search results, built from the calendar.
- [ ] Trip pages (Catalina, Channel Islands, Bonaire…) with real photos.
- [ ] Gear service page, for searches like "regulator service Bakersfield".

---

## GitHub and Pages settings

What each setting should be. ✅ means it's already set that way (checked 2026-12-04). ⬜ means it still needs doing.
Repository: `tonythor/bakersfield-scuba-center` (public; GitHub Pages on a free account requires that). It was
renamed from `bakersfieldscubacenter`; GitHub forwards the old name, and the website address doesn't change.

### GitHub Pages (repo → Settings → Pages)
| Setting | Value | |
|---|---|---|
| Source | Deploy from a branch | ✅ |
| Branch / folder | `main` / `/ (root)` | ✅ |
| Custom domain | `bakersfieldscubacenter.com` (**no** `www.`) | ✅ |
| Enforce HTTPS | On | ✅ |
| `CNAME` file in the repo | contains `bakersfieldscubacenter.com`; GitHub manages it, don't edit by hand | ✅ |
| Environment `github-pages` (Settings → Environments) | Deployment branches: `main` only | ✅ |

### DNS at GoDaddy (My Products → bakersfieldscubacenter.com → DNS)
| Type | Name | Value | |
|---|---|---|---|
| A | @ | 185.199.108.153 | ✅ |
| A | @ | 185.199.109.153 | ✅ |
| A | @ | 185.199.110.153 | ✅ |
| A | @ | 185.199.111.153 | ✅ |
| AAAA | @ | 2606:50c0:8000::153 | ✅ |
| AAAA | @ | 2606:50c0:8001::153 | ✅ |
| AAAA | @ | 2606:50c0:8002::153 | ✅ |
| AAAA | @ | 2606:50c0:8003::153 | ✅ |
| CNAME | www | tonythor.github.io | ✅ |
| TXT | @ | `google-site-verification=…` (Search Console; leave it) | ✅ |
| TXT | `_github-pages-challenge-tonythor` | GitHub domain verification code; leave it | ✅ |

No old Website Builder `A` records (76.223.105.230, 13.248.243.5). Email isn't affected: the shop uses Gmail.

### Protect the `main` branch (repo → Settings → Rules → Rulesets → New branch ruleset)
Everything on `main` goes live within a minute, so changes should come in through a pull request that
has passed the site check.

| Setting | Value | |
|---|---|---|
| Ruleset name / Enforcement | `ProtectMain` / **Active** | ✅ |
| Target branches | `main` | ✅ |
| Restrict deletions | On | ✅ |
| Block force pushes | On | ✅ |
| Require a pull request before merging | On. Required approvals: **0** (with one maintainer, GitHub won't let you approve your own pull request) | ✅ |
| Require status checks to pass | On, with required check **`check`** (the job inside the "Site check" workflow; source GitHub Actions). "Require branches to be up to date" is optional | ✅ |
| Require linear history | On (keeps history simple; works with squash merging) | ✅ |
| Bypass list | Empty. With 0 required approvals you can still merge your own pull requests, and nobody, including you, can push straight to `main` | ✅ |

Only people you add as collaborators can push to this repository; strangers never can. These rules also
protect against your own accidental pushes.

**Working with these rules on:**
```
git switch -c update-dive-trips          # new branch for the change
# ...edit, then:
make build
git add -A && git commit -m "Add dive trips page"
git push -u origin update-dive-trips
gh pr create --fill                      # or open the pull request on github.com
gh pr merge --squash --delete-branch     # after the green check
git switch main && git pull
```

### Keep outsiders out (repo → Settings → General)
| Setting | Value | Why | |
|---|---|---|---|
| Collaborators (Settings → Collaborators) | Only `tonythor`. Add people only by name | Nobody else can push | ✅ |
| Issues | Off | A website doesn't need public bug reports or spam | ✅ |
| Wikis | Off | Not used; anyone signed in could edit a public wiki unless restricted | ✅ |
| Projects | Off | Not used | ✅ |
| Discussions | Off | Not used | ✅ |
| Pull requests from outsiders | Allowed by GitHub on any public repo; they can't merge, and you can close them | — | ✅ |
| Allow merge commits / rebase merging | Off | Squash only keeps one tidy commit per change | ✅ |
| Allow squash merging | On | | ✅ |
| Automatically delete head branches | On | Cleans up after each merged PR | ✅ |
| Temporary interaction limits (Settings → Moderation options) | Use only if strangers start spamming: *Limit to prior contributors* for up to 6 months | Emergency brake | — |

### GitHub Actions (repo → Settings → Actions → General)
| Setting | Value | |
|---|---|---|
| Actions permissions | **Allow tonythor, and select non-tonythor, actions** → tick **Allow actions created by GitHub** (nothing else). The site check and the Pages build both use GitHub's own actions. *Not* "Allow tonythor actions only", which blocks them. "Require actions to be pinned to a full-length commit SHA": off | ✅ |
| Fork pull request workflows | **Require approval for all external contributors**, so outsiders' pull requests can't run code | ✅ |
| Workflow permissions | **Read** repository contents | ✅ |
| Allow Actions to create and approve pull requests | Off | ✅ |

### Security (repo → Settings → Advanced Security)
| Setting | Value | |
|---|---|---|
| Secret scanning + push protection | On (free for public repos; blocks accidentally pushing passwords or keys) | ✅ |
| Private vulnerability reporting | Optional | — |

### Account and domain safety
| Where | Setting | |
|---|---|---|
| GitHub → profile picture → Settings → Pages | **Verified domain** `bakersfieldscubacenter.com` (add the TXT record GitHub shows, then click Verify). Stops anyone else attaching the domain to their GitHub site. DNS record in place; make sure the page says **Verified** | ✅ |
| GitHub → Settings → Password and authentication | Two-factor authentication on | ⬜ check |
| GoDaddy → Domains → bakersfieldscubacenter.com | **Auto-renew on** (expires 2027-09-23) and **Domain lock on** (blocks transfers) | ⬜ check |
| GoDaddy account | Two-step verification on. Contact email is one the shop still reads | ⬜ check |

### If something goes wrong
- **Site down or broken after a change:** on GitHub, open the last merged pull request and click **Revert**, then
  merge the revert. The site rolls back within a minute or two.
- **Red ✗ on a pull request:** run `make build` locally, commit and push to the same branch.
- **Emergency fallback to GoDaddy** (only until Website Builder is cancelled): replace the GoDaddy `A` records with
  76.223.105.230 and 13.248.243.5 and delete the `AAAA` records.
- **HTTPS warning in the browser:** Settings → Pages. If the domain shows an error, save the custom domain again
  once and wait an hour.

---

## Done

Plain-language list of every change and correction, newest first, to go over with the shop.

### 2026-12-10

#### Links match the addresses Google indexes
- Search Console listed 17 pages as "Alternate page with proper canonical tag". Google had found them at
  their `.html` addresses (e.g. `/tony-fraser.html`), because every menu and in-page link used those, while
  each page tells Google its real address is the clean one (`/tony-fraser`). The mixed signals slow indexing.
- Every link on the site now uses the clean address, the same one in the sitemap and canonical tags.
  Old `.html` links people saved still work.
- The site check now flags any new `.html` link, so this can't creep back.
- The "page not found" page now loads its styles and photos correctly at any address depth.

### 2026-12-04

#### Link previews
- When someone texts or posts a link to the home page, the preview now reads **"Bakersfield Scuba Center,
  Bakersfield's PADI 5-Star Dive Shop"**. It used to show only "Scuba Classes & Dive Shop", because iMessage
  dropped the shop name.

#### Google Analytics
- Installed **Google Tag Manager** (container `GTM-P4VD24HL`) on every page. Google Analytics 4
  (`G-3YTVC7Y85F`) runs inside it and counts visits, page views, scrolling, outbound links and form use.
  New tracking can be added in Tag Manager without changing the website.

### 2026-12-03

#### Website went live on GitHub Pages
- Moved off GoDaddy Website Builder. The site is now served free by GitHub Pages from the `main` branch.
- GoDaddy DNS points the domain at GitHub (all 8 records listed in the settings section above).
- Custom domain `bakersfieldscubacenter.com` with **HTTPS enforced**. The certificate covers both the bare and
  `www` addresses and renews automatically.
- `www.` and `http://` both forward to `https://bakersfieldscubacenter.com`.
- Old GoDaddy addresses (e.g. `/home`, `/admin-nitrox`, `/elaina-garcia`) forward to the right new pages.
- Google Search Console is verified by a DNS record on the domain.
- The automatic "Site check" (broken links, missing titles) passes on every push.
- GitHub repository renamed to `bakersfield-scuba-center` and locked down: `main` can't be deleted or
  force-pushed, every change goes through a pull request that must pass the site check, squash merges only,
  Issues/Wiki/Projects off, only GitHub's own Actions allowed, outsiders' workflows need approval, and secret
  scanning is on.
- Domain verified on GitHub (DNS record added), so nobody else can attach it to their own GitHub site.

#### Facebook
- **Added the shop's Facebook page** (facebook.com/bakersfieldscuba) to every page's footer and the
  contact page, and to the business information Google reads, so Google knows the page and the
  website belong to the same shop.

#### Class calendar
- **The shop's Google Calendar is now on the home page** ("Upcoming courses & events"). Anything added
  to the bakersfieldscuba at gmail dot com calendar shows up on the website automatically, on phones as a list.

#### Staff
- **Removed Elaina Garcia.** She no longer teaches at the shop. Her page, photo, menu link and
  team card are gone. Anyone visiting her old page address is sent to the team page.

#### Courses removed
- **Multilevel Diver specialty removed.** PADI no longer lists it in the 2026 Instructor Manual. The
  page and its old GoDaddy address now forward to the specialty course list. (Steve's bio still lists
  it among his instructor ratings, which is his history and left as is.)

#### Course prerequisites (checked against the PADI Instructor Manual 2026)
- **Divemaster:** added that **Advanced Open Water** is required (the page only said Rescue Diver), a
  doctor-signed medical statement within 12 months, and the 60 logged dives (including night, deep and
  navigation) needed to finish the course.
- **Instructor (IDC):** added the **18-year minimum age**, that the 60 logged dives must include night,
  deep and navigation dives, and the rescue assessment for candidates who aren't PADI Divemasters.
- **Tec 50, Tec Trimix 65 and Tec Trimix:** added **Rescue Diver**, which all three require.
- **Tec Trimix:** the prerequisite is now Tec 50 (it said "Tec 50 or Tec Trimix 65").
- **Tec 40:** the prerequisite is now Deep Diver (or qualifying certification). The old page also accepted
  "10 dives to 30 m" instead, which isn't in the manual.
- **ReActivate:** PADI Scuba Divers now qualify, not just divers with 4 open water dives. The in-water
  session was listed as optional, but the manual **requires** it for the ReActivate card.
- **Advanced Open Water:** the prerequisite is now (Junior) Open Water Diver, and the page notes that
  kids aged 10–11 can earn Junior Adventure Diver.
- **Rescue Diver:** Advanced Open Water Divers qualify too, and the CPR/first aid (EFR) course can be
  taken along with Rescue.
- **DSMB, Enriched Air (Nitrox), Full Face Mask:** Junior Open Water Divers qualify.
- **Digital Underwater Photographer:** 1 or 2 dives (was 2). The prerequisite is (Junior) Open Water.
- **Dive Against Debris:** the prerequisite is (Junior) Open Water Diver. Freediver and Advanced Mermaid
  were removed because the manual doesn't list them.
- **Master Scuba Diver:** notes that TecRec, Public Safety Diver, Freediver and Mermaid courses count
  toward the five specialties.
- **Discover Scuba:** the page had no requirements at all. Added: no experience needed, age 10+,
  medical questionnaire, pool or calm water with an optional dive to 12 m/40 ft, 1–3 hours.
- **Sidemount:** the page had no requirements. Added: Sidemount Diver is Open Water + age 15, 3 dives;
  Tec Sidemount is Advanced Open Water + age 18, 5 dives.
- *Not changed:* logged-dive counts on the Tec 40/45/50, Trimix and Rebreather pages. They come from
  PADI's separate TecRec guides, and we're trusting the existing numbers.
- *Already correct:* Boat, Dry Suit, Altitude, Shark Conservation, Deep, DPV, Drift, Fish ID,
  Equipment, Coral Reef, Emergency Oxygen, Open Water, Tec 45, Rebreather.

#### Course pages rewritten
The old pages were short and mostly reworded PADI marketing text. They now have original copy, a
"what you'll learn" list, what happens on the dives, and common questions.
- **Boat Diver**
- **Delayed Surface Marker Buoy (DSMB)**
- **Dive Against Debris**
- **Dry Suit Diver**

#### Search (SEO) changes
- Question-and-answer sections are now also published in the format Google and AI search
  read directly (FAQ structured data).
- Each specialty page's "more courses" links now point to related courses (e.g. Boat Diver → DSMB,
  Drift, Deep) instead of the same six alphabetical ones.
- Headlines now include "Bakersfield" on the Nitrox, Scuba Refresher, Dry Suit, Deep Diver and team pages.
- Course prerequisites in Google's course data now match the corrected pages.


### 2026-12-02: the move off GoDaddy

#### Wrong or misleading information fixed
- **Business hours in Google's data were wrong.** GoDaddy's hidden business data said Mon/Sat/Sun 9–5,
  contradicting the real hours (Tue–Fri 12–6, other days by appointment). Corrected.
- **Leftover template text removed:** GoDaddy placeholders such as "Display real testimonials" and
  "Share the big news".
- **Copy-paste mistakes fixed:**
  - The Dry Suit page had a section from another course.
  - The Multilevel page's equipment section was copied from elsewhere.
  - The Deep Diver page had a stray sentence.
- **Wrong photo replaced:** the Tec 45 page showed a stock photo of a coconut.
- **Medical form links** now go to PADI's current medical statement PDF.
- **Empty staff pages removed:** five staff pages with no content (Jason Harris, Cari Meyer, Johanna Hoyte,
  Todd McBride, Michael Heimer) now forward to the team page.
- **Broken links** found on the old site were fixed.

#### Filled in
- **Tec Trimix / Trimix 65 prerequisites** were partly blank and were filled in from PADI standards.

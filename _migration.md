# Migration notes: bakersfieldscubacenter.com

Everything about moving the shop's website off GoDaddy, in one place:

1. [To do](#1-to-do): what's left, with checkboxes
2. [Double check](#2-double-check-with-peggy-and-steve): things to confirm with Peggy and Steve
3. [Deploy](#3-deploy-step-by-step): step-by-step instructions to go live
4. [Change list](#4-change-list): everything changed or corrected on the website, newest first

When something gets done, tick or delete it in sections 1–2 and add a line to section 4.
This file is in the GitHub repository but **not** on the website (files starting with `_` are never
published). The repository is public, so keep anything private out of it.

---

## 1. To do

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

### Going live
- [ ] Deploy. See [section 3](#3-deploy-step-by-step).

### Website ideas (next rounds)
- [ ] "Review us on Google" buttons (needs the review link).
- [ ] Contact form that sends directly instead of opening the visitor's email app (free Formspree
      link in `js/main.js`).
- [ ] Publish upcoming classes as text Google can read, with event data for search results, built from the calendar.
- [ ] Trip pages (Catalina, Channel Islands, Bonaire…) with real photos.
- [ ] Gear service page, for searches like "regulator service Bakersfield".

---

## 2. Double check with Peggy and Steve

- [ ] **Business name and hours.** Other directories list the shop as **"Bakersfield SCUBA"** with hours
      **Mon–Fri 9–6, closed weekends**. The website says **"Bakersfield Scuba Center"**, **Tue–Fri 12–6, other days by
      appointment**. Which is right? Google ranks shops higher when name, address, phone and hours match
      everywhere, so the Google listing should be updated to match too.
- [ ] **Founding year.** The logo says "Est. 2011", but the old home page said "almost 2 decades".
- [ ] **Nearby towns students come from.** The site tells Google the shop serves Oildale, Shafter, Delano,
      Tehachapi, Taft, Arvin and Wasco. Trim or add.
- [ ] **New course page wording.** The DSMB page says the shop sells DSMBs and reels. The Dry Suit page says "talk to
      us about suit options for training". Is that accurate?
- [ ] **Course prerequisites.** All were checked against the PADI Instructor Manual 2026 (details in section 4).
      Skim the list for anything the shop does differently.
- [ ] **Removed from the site:** Elaina Garcia (no longer teaching) and the Multilevel Diver course (retired
      by PADI). Is anyone or anything else out of date?
- [ ] **Public calendar.** Everything on the bakersfieldscuba at gmail dot com calendar shows on the website, so keep
      personal appointments off it.

---

## 3. Deploy, step by step

**The site is ready.** These steps put it live on GitHub Pages (free). Until step 6, the GoDaddy site
stays live and nothing changes for customers.

### What GoDaddy controls today

| Thing | Where it is now | What happens |
|---|---|---|
| Domain `bakersfieldscubacenter.com` | GoDaddy. Registered 2022-09-23, **expires 2027-09-23** | Stays at GoDaddy. Only the DNS records change. |
| DNS | GoDaddy (`ns51/ns52.domaincontrol.com`) | Edit 9 records (step 6). |
| Website | GoDaddy Website Builder | Replaced by this repository on GitHub Pages. |
| Email | **Not GoDaddy**: Gmail (bakersfieldscuba at gmail dot com), no MX records | Nothing to do. |
| Contact forms | GoDaddy's form service | The new form opens the visitor's email app. Optional Formspree later. |
| Events calendar | Inside GoDaddy's builder | Replaced by the Google Calendar embed. Copy any GoDaddy-only events first. |
| Analytics | GoDaddy's own only | Google Search Console (step 9). |

### Step 1: Commit and push (on this computer)
```
cd bakersfieldscubacenter
make build          # refreshes every page and runs the check; should say "no problems found"
git add -A
git commit -m "New Bakersfield Scuba Center website"
git push
```
On GitHub, the **Actions** tab should show a green ✓ for "Site check".

### Step 2: Turn on GitHub Pages
GitHub → `tonythor/bakersfieldscubacenter` → **Settings → Pages**
- *Source:* **Deploy from a branch**
- *Branch:* **main**, folder **/ (root)** → **Save**

After a minute or two, the test site is at **https://tonythor.github.io/bakersfieldscubacenter/**.

### Step 3: Test the test site
- [ ] Home page, menus (on a phone too), a few course pages, the team page.
- [ ] The phone number tap-to-call works on a phone.
- [ ] The calendar shows on the home page.
- [ ] The contact form opens an email with the message filled in.
- [ ] Old addresses forward: add `/home`, `/admin-nitrox` and `/elaina-garcia` to the end of the test URL.

### Step 4: Protect the domain on GitHub
GitHub → your **profile picture → Settings → Pages** (account settings, not the repo) → **Add a domain** →
`bakersfieldscubacenter.com`. GitHub shows a **TXT** record. Add it in GoDaddy DNS (step 6 shows where),
then click **Verify**. After that, nobody else can attach the domain to their own GitHub site.

### Step 5: Turn on auto-renew at GoDaddy
GoDaddy → **My Products → Domains → bakersfieldscubacenter.com → Auto-renew: On**. It expires
2027-09-23. The shop lost a domain once before, so don't let this one lapse.

### Step 6: Point the domain at GitHub
GoDaddy → **My Products → bakersfieldscubacenter.com → DNS**.
1. **Delete** the existing `A` records for `@` (they point to the Website Builder: 76.223.105.230 and
   13.248.243.5). If a `CNAME` for `www` exists, edit it instead of adding a new one.
2. **Add** these:

| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | tonythor.github.io |

3. Leave everything else alone (TXT, MX and so on).

If GoDaddy refuses because "Website Builder is connected to this domain", disconnect the domain inside
Website Builder first. That does **not** cancel the Website Builder plan.

### Step 7: Set the custom domain on GitHub
Repo → **Settings → Pages → Custom domain** → `bakersfieldscubacenter.com` → **Save**.
- This adds a `CNAME` file to the repository. On this computer, run `git pull` afterwards.
- Wait for the DNS check to pass (minutes to a few hours), then tick **Enforce HTTPS**. The certificate can
  take up to a day.
- Check that `https://bakersfieldscubacenter.com` and `https://www.bakersfieldscubacenter.com` both load the
  new site. `www` forwards to the main address automatically.

### Step 8: Re-test on the real address
Repeat the step 3 checklist on `https://bakersfieldscubacenter.com`.

### Step 9: Tell Google
1. **Google Search Console** (search.google.com/search-console) → Add property → **URL prefix** →
   `https://bakersfieldscubacenter.com/` → choose the **HTML tag** method and copy the code inside
   `content="…"`.
2. Paste the code into `_seo/seo.json` → `site.verification.google`, then run `make build`, commit and push.
   Click **Verify** in Search Console.
3. **Sitemaps** → submit `sitemap.xml`.
4. **URL Inspection** → check a couple of old addresses (e.g. `/admin-nitrox`) and the home page.
5. Optional: do the same in **Bing Webmaster Tools** (it can import from Search Console).

### Step 10: Update links elsewhere
Make sure these point to `https://bakersfieldscubacenter.com`: the Google listing, Facebook, the PADI Dive
Shop Locator and Yelp. Use the same name, address, phone and hours on all of them (see section 2).

### Step 11: Cancel GoDaddy Website Builder (wait 1–2 weeks)
Once the new site has been live and working for a week or two, and the GoDaddy events and contacts have been
saved (section 1), cancel **Website Builder only**. **Keep the domain** and its auto-renew.

### If something goes wrong
- **Site down after the DNS change:** put the two old `A` records back (76.223.105.230 and 13.248.243.5),
  delete the new ones, and the GoDaddy site returns within about an hour.
- **Red ✗ on a commit:** run `make build`, then commit and push again.
- **A page looks wrong:** preview locally with `make serve` (http://localhost:8000) before pushing.

---

## 4. Change list

Plain-language list of every change and correction, newest first.

### 2026-12-03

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

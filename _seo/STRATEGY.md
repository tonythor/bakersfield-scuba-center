# SEO strategy: Bakersfield Scuba Center

Goal: when someone near Bakersfield searches for scuba diving, lessons,
certification or a dive shop, Bakersfield Scuba Center gets the click.

We compete on our own name and our real strengths (family owned, PADI
5-Star IDC, real instructors, real trips). We don't mention, target or
compare ourselves to any other business or domain.

## How this folder works

| File | What it is |
|---|---|
| `seo.json` | **The control panel.** Every page's title, description, share image, schema type and sitemap priority, plus the business facts (address, phone, hours, service area) and redirects from old GoDaddy URLs. |
| `../_scripts/apply_seo.py` | Writes `seo.json` into every page's `<head>` and regenerates `sitemap.xml`, `robots.txt`, the redirect pages, `_redirects` and `.htaccess`. It also prints an audit. |
| `STRATEGY.md` | This plan. |

```
make check   # audit only
make seo     # apply + audit
```

The script only ever touches the block between `<!-- SEO:BEGIN -->` and
`<!-- SEO:END -->` in each page. Page wording lives in the HTML itself.

### Fields per page (in `seo.json`)

- `title`: shown as the blue link in Google. Aim for 50–60 characters, most important words first.
- `og_title` (optional): the title shown when the page is shared by text message, Facebook, etc. Use it when the
  Google title doesn't read well there. Avoid `|` or ` - ` next to the shop name, because iMessage strips the site name
  when it's set off that way.
- `description`: the grey text under the link. Aim for 120–160 characters and give people a reason to click.
- `image`: the picture used when the page is shared (Facebook, iMessage). Defaults to the group photo.
- `schema`: `Course`, `Person`, `AboutPage`, `ContactPage` or `CollectionPage`. Controls the structured data Google reads.
- `priority`: sitemap hint from 0.0 to 1.0.
- `noindex`: `true` keeps a page out of Google.
- `target`: the searches this page is meant to win. These are notes for us; nothing is published.

### Site-wide switches (`site` in `seo.json`)

- `verification.google` / `verification.bing`: paste the code from Search Console / Bing Webmaster Tools.
- `analytics.gtm_container_id`: the Google Tag Manager container (`GTM-P4VD24HL`), on every page. Google
  Analytics and other tags are added **inside Tag Manager** (tagmanager.google.com), so changing them needs no
  website change.
- `analytics.ga4_measurement_id`: only for adding Google Analytics directly, without Tag Manager. Leave it empty
  while Tag Manager is in use, or every visit is counted twice.
- `clean_urls`: `true` gives URLs like `/padi-open-water-course` (same as the old GoDaddy URLs). Internal links must use the same form, root-relative (`href="/courses"`, `href="/"` for home), never `courses.html`; otherwise Google finds the `.html` copy, sees the canonical pointing elsewhere and reports it as an "Alternate page". `make check` flags `.html` links.
- `redirect_stubs`: `true` while hosted on GitHub Pages, which can't do real server redirects. Each old URL gets a tiny page (e.g. `home.html`) that forwards to the new one. Set it to `false` on Netlify, Cloudflare Pages or Apache, which use `_redirects` / `.htaccess` instead.

## What's already done

- Unique, keyword-led title and description on all 46 indexable pages.
- `LocalBusiness` structured data with the **correct hours**. GoDaddy's version said
  Mon/Sat/Sun 9–5, which contradicted the page and Google.
- `Course` data on every course page, `Person` data on staff pages, and breadcrumbs on all pages.
- The old URLs are kept or redirected (the 17 "admin-…" pages and the "-2"/"-1" duplicates),
  so existing Google rankings carry over. On GitHub Pages these are instant HTML redirects with a
  canonical link, which Google treats like a permanent redirect.
- The 5 empty staff pages that GoDaddy listed in the sitemap are gone (redirected to `/staff`).
- Fast pages: no page builder, compressed images, one CSS file and one small JS file, which helps Core Web Vitals.
- Phone-first layout with a tap-to-call button, map, hours and address on every page (in the footer).
- Descriptive image filenames and alt text.
- Internal linking: a course hub, related-course links and footer links to the money pages.

## The biggest levers, in order

For "scuba diving Bakersfield" the **map pack** (the 3 businesses with a map)
gets most of the clicks, and it is driven mostly by the Google Business Profile, not the website.

1. **Google Business Profile** (business.google.com)
   - Claim and verify it. Name exactly `Bakersfield Scuba Center`, the same address and phone as the site.
   - Primary category: *Scuba instructor* or *Dive shop*. Add the other as secondary, plus *Sporting goods store*.
   - Hours: Tue–Fri 12–6. Mon/Sat/Sun can't say "by appointment" in hours, so put that in the description.
   - Website: `https://bakersfieldscubacenter.com`. Appointment link: `/sign-up-today`.
   - Add services (each course), lots of real photos, and post trips and classes weekly.
   - **Reviews** matter most. Ask every graduating class and reply to every review.
2. **Google Search Console** (search.google.com/search-console)
   - Add the domain, put the code in `verification.google`, run `make seo`, and submit `/sitemap.xml`.
   - Watch "Queries" to see what people actually search, then tune titles and descriptions here.
3. **Bing Webmaster Tools + Bing Places + Apple Business Connect** (Apple Maps / Siri).
4. **Name, address and phone the same everywhere**: PADI Dive Shop Locator, Yelp, Facebook,
   Instagram, DAN, the Chamber of Commerce. Add each profile URL to `business.same_as` in `seo.json`.
5. **Local links**: Kern County Search & Rescue, Aqua-Vets, the Bakersfield Chamber, local news
   about trips and veterans programs, partner pools.
6. **Content people search for** (next round; tell Claude to add these):
   - Prices or "starting at" prices on course pages. People search "scuba certification cost Bakersfield".
   - The real class schedule on the page (Google Calendar is set up; add a calendar ID at the top of `js/main.js`).
   - Trip pages (Catalina, Channel Islands, Bonaire…) with photos, which get searched and shared.
   - Pages for nearby towns only if there's something real to say (where students come from, pool locations).
   - Gear service page (ScubaPro Certified Master Technician): "regulator service Bakersfield".

## Target keyword map

| Search | Page |
|---|---|
| bakersfield scuba, scuba diving bakersfield, dive shop bakersfield | `/` (home) |
| scuba certification bakersfield, learn to scuba dive bakersfield | `/padi-open-water-course` |
| scuba classes bakersfield | `/courses` |
| try scuba bakersfield | `/padi-discover-scuba` |
| scuba refresher | `/padi-reactivate-scuba-refresher` |
| nitrox certification bakersfield | `/specialty-enriched-air-nitrox` |
| cpr / first aid class bakersfield | `/1st-aid-certifications` |
| scuba instructor bakersfield | `/staff`, `/padi-ow-scuba-instructor` |
| technical / sidemount diving california | `/padi-tec-40`, `/padi-tec-sidemount-diver` |

## Things to confirm with the shop

- The logo says **Est. 2011**, but the old home page said "serving the Central Valley for
  almost 2 decades". Pick one. `founding_date` in `seo.json` is currently 2011.
- `business.area_served` lists nearby towns (Oildale, Shafter, Delano, Tehachapi, Taft, Arvin,
  Wasco). Trim it to where students really come from.
- Social profile URLs for `same_as` (Facebook, Instagram, Yelp).
- Tec Trimix / Trimix 65 prerequisites were partly missing on the old site and were filled in from
  PADI's published standards. Have Steve check them.

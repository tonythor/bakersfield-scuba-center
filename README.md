# bakersfieldscubacenter.com

The website for **Bakersfield Scuba Center**, a family-owned PADI 5-Star IDC dive shop at
1918 G Street, Bakersfield, CA.

It's plain HTML, one stylesheet and one small script, with no frameworks, no build service and no
monthly fees. GitHub Pages publishes this repository for free. Push to `main` and the live site
updates in about a minute.

## What's where

| Path | What it is | Published? |
|---|---|---|
| `*.html` | The pages. `index.html` is the home page. | yes |
| `css/style.css` | The one stylesheet (colors at the top). | yes |
| `js/main.js` | The one script: mobile menu, videos, calendar, contact form. **Settings at the top.** | yes |
| `images/` | All photos and logos. | yes |
| `sitemap.xml`, `robots.txt` | For search engines. **Generated; don't edit by hand.** | yes |
| `home.html`, `admin-*.html`, … | Tiny pages that forward old GoDaddy URLs to the new ones. **Generated.** | yes |
| `_layout/` | The shared header (menu) and footer, copied into every page by `make layout`. | no |
| `_seo/` | **The SEO control panel.** `seo.json` holds every page title, description and Google business data. `STRATEGY.md` is the plan. | no |
| `_scripts/` | The small Python tools behind the `make` commands (standard library only). | no |
| **`_migration.md`** | **Start here.** To-do list, the correct GitHub/Pages/DNS settings, and the list of everything done. | no |
| `_redirects`, `.htaccess` | Redirect rules for Netlify/Cloudflare or Apache, in case the site ever moves hosts. **Generated.** | no |

Anything in a folder starting with `_` is never published (`_config.yml` controls this).

## Everyday changes

You need a Mac or PC with `git`, `make` and `python3` (built into macOS). Nothing to install.

```
make serve     # preview at http://localhost:8000 (Ctrl+C to stop)
make build     # run before every commit: refreshes menus/footer, SEO tags, sitemap
make check     # look for broken links, missing titles, etc. Changes nothing
```

**Change wording on a page:** open the `.html` file and edit inside `<main>`. Leave the
`<!-- SEO -->`, `<!-- HEADER -->` and `<!-- FOOTER -->` blocks alone, because they get overwritten.

**Change the menu, footer, phone or hours in the header:** edit `_layout/header.html` or
`_layout/footer.html`, then `make build`.

**Change a Google title or description, or business info (hours, address):** edit
`_seo/seo.json`, then `make build`. See `_seo/STRATEGY.md`.

**Add a photo:**
```
make photo FILE=~/Desktop/IMG_1234.jpg NAME=catalina-kelp-dive
```
This resizes the photo, compresses it and **strips GPS location data**, then saves it as
`images/catalina-kelp-dive.jpg`. It needs ImageMagick (`brew install imagemagick`). Use
lowercase names with hyphens that describe the photo, because Google reads them. Always give
images an `alt="…"` description.

**Add a page:**
1. Copy the most similar page, e.g. `cp specialty-deep-diver.html specialty-night-diver.html`.
2. Change its content inside `<main>`, including the breadcrumb and the `<h1>`.
3. Add an entry for it under `pages` in `_seo/seo.json`, copying a neighbour's.
4. Link to it from at least one other page (and the menu in `_layout/header.html` if it belongs there),
   using the clean address without `.html`: `<a href="/specialty-night-diver">`.
5. Run `make build`. The audit will tell you if anything is missing.

**Remove or rename a page:** delete or rename the file, remove or rename its `seo.json` entry, and
add the old address to `redirects` in `seo.json` (e.g. `"/old-name": "/new-name"`) so Google and
bookmarks follow it. Then run `make build`.

**Settings** at the top of `js/main.js`:
- `googleCalendarId`: shows the "Upcoming classes & trips" calendar on the home page.
- `formEndpoint`: a [Formspree](https://formspree.io) form URL, so the sign-up form sends directly.
  While it's empty, the form opens the visitor's email app with the message filled in.

**Publish:** changes go live a minute after they reach `main`. With the branch rules from
`_migration.md` turned on, every change goes through a pull request:
```
git switch -c dry-suit-dates             # a branch for the change
make build
git add -A
git commit -m "Update dry suit course dates"
git push -u origin dry-suit-dates
gh pr create --fill                      # or open the pull request on github.com
gh pr merge --squash --delete-branch     # once the "Site check" is green
git switch main && git pull
```
The "Site check" runs on every pull request. A red ✗ means `make build` wasn't run or a link is
broken: fix it on the same branch and push again.

## Hosting

The site is live on GitHub Pages at https://bakersfieldscubacenter.com, with the domain still registered
at GoDaddy. Every setting (Pages, DNS records, branch rules, security) is listed in
[`_migration.md`](_migration.md#github-and-pages-settings).

## Moving hosts later

Nothing here is GitHub-specific. To move to Netlify or Cloudflare Pages (which give real
server-side redirects), set `"redirect_stubs": false` in `_seo/seo.json`, run `make build`, and
deploy the repo. The generated `_redirects` file takes over. On Apache/cPanel hosting, upload the
files and `.htaccess` does the same job.

## Contact

Bakersfield Scuba Center: bakersfieldscuba at gmail dot com

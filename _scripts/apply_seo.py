#!/usr/bin/env python3
"""Apply the SEO plan in _seo/seo.json to every page of the website.

    python3 _scripts/apply_seo.py           # write everything + print the audit
    python3 _scripts/apply_seo.py --check   # audit only, change nothing;
                                            # exits 1 if the audit finds problems

What it writes
  * Each page's <head> block between <!-- SEO:BEGIN --> and <!-- SEO:END -->:
    <title>, meta description, canonical URL, robots, Open Graph/Twitter
    tags, favicons, search-engine verification tags, optional Google
    Analytics, and schema.org JSON-LD (LocalBusiness, BreadcrumbList,
    Course, Person, ...).
  * sitemap.xml and robots.txt
  * Redirects from old GoDaddy URLs, for every common host:
      HTML redirect stubs, e.g. home.html (GitHub Pages; "redirect_stubs": true)
      _redirects   (Netlify, Cloudflare Pages)
      .htaccess    (Apache / most shared hosting)

What it checks (the audit)
  title/description length and duplicates, pages missing from seo.json,
  missing or multiple <h1>, images without alt text, broken internal links,
  and pages nothing links to.

Only the SEO block in each page is touched; page content is never changed.
Python 3.8+ standard library only.
"""
import datetime
import html
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

from imgsize import image_size

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = ROOT  # the website is the repository root (GitHub Pages serves it as-is)
CONFIG = os.path.join(ROOT, "_seo", "seo.json")
STUB_MARK = "<title>Moved</title>"

TITLE_MAX, TITLE_MIN = 60, 25
DESC_MAX, DESC_MIN = 160, 70


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class PageScan(HTMLParser):
    """Collects h1s, breadcrumb trail, images, links and FAQ questions from a page body.

    FAQs: inside any element with class "faq", each <details> is one question:
    its <summary> is the question and the rest of its text is the answer.
    """

    def __init__(self):
        super().__init__()
        self.h1 = []
        self._in_h1 = False
        self.crumbs = []
        self._in_crumb = False
        self._crumb_href = None
        self._crumb_text = ""
        self.imgs = []
        self.links = []
        self.faqs = []
        self._faq_depth = 0      # >0 while inside a .faq block
        self._faq_part = None    # "q" or "a" while reading a <details>

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self._faq_depth and tag == "div":
            self._faq_depth += 1
        elif tag == "div" and "faq" in (a.get("class") or "").split():
            self._faq_depth = 1
        if self._faq_depth and tag == "details":
            self.faqs.append(["", ""])
            self._faq_part = "a"
        if self._faq_depth and tag == "summary":
            self._faq_part = "q"
        if tag == "h1":
            self._in_h1 = True
            self.h1.append("")
        if tag == "nav" and "breadcrumb" in (a.get("class") or ""):
            self._in_crumb = True
        if self._in_crumb and tag in ("a", "span"):
            self._crumb_href = a.get("href") if tag == "a" else None
            self._crumb_text = ""
        if tag == "img":
            self.imgs.append(a)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])

    def handle_endtag(self, tag):
        if self._faq_depth and tag == "div":
            self._faq_depth -= 1
        if tag == "summary" and self._faq_part == "q":
            self._faq_part = "a"
        if tag == "details":
            self._faq_part = None
        if tag == "h1":
            self._in_h1 = False
        if self._in_crumb and tag in ("a", "span") and self._crumb_text.strip():
            self.crumbs.append((self._crumb_text.strip(), self._crumb_href))
            self._crumb_text = ""
        if tag == "nav":
            self._in_crumb = False

    def handle_data(self, data):
        if self._faq_depth and self._faq_part and self.faqs:
            self.faqs[-1][0 if self._faq_part == "q" else 1] += data
        if self._in_h1:
            self.h1[-1] += data
        if self._in_crumb:
            self._crumb_text += data


class SEO:
    def __init__(self, cfg):
        self.cfg = cfg
        self.site = cfg["site"]
        self.biz = cfg["business"]
        self.pages = cfg["pages"]
        self.base = self.site["base_url"].rstrip("/")
        self.biz_id = self.base + "/#business"

    # URLs ---------------------------------------------------------------
    def url(self, slug):
        """Absolute public URL for a page slug (file name without .html)."""
        if slug in ("index", ""):
            return self.base + "/"
        return f"{self.base}/{slug}" + ("" if self.site.get("clean_urls", True) else ".html")

    def href_to_slug(self, href):
        h = href.split("#")[0].split("?")[0]
        if not h or "://" in h or h.startswith(("mailto:", "tel:")):
            return None
        return os.path.splitext(os.path.basename(h))[0] or "index"

    def img_url(self, rel):
        return f"{self.base}/{rel.lstrip('/')}"

    # JSON-LD -----------------------------------------------------------
    def business_ld(self):
        b = self.biz
        ld = {
            "@type": b.get("type", "LocalBusiness"),
            "@id": self.biz_id,
            "name": b["name"],
            "url": self.base + "/",
            "telephone": b["telephone"],
            "email": b.get("email"),
            "image": [self.img_url(i) for i in b.get("images", [])],
            "logo": self.img_url(self.site["logo"]),
            "description": b.get("description"),
            "address": {"@type": "PostalAddress", **b["address"]},
            "geo": {"@type": "GeoCoordinates", **b["geo"]},
            "hasMap": b.get("map_url"),
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": h["days"], "opens": h["opens"], "closes": h["closes"]}
                for h in b.get("hours", [])
            ],
            "areaServed": [{"@type": "Place", "name": a} for a in b.get("area_served", [])],
            "priceRange": b.get("price_range"),
            "foundingDate": b.get("founding_date"),
            "sameAs": [s for s in b.get("same_as", []) if s],
            "knowsAbout": b.get("knows_about"),
            "memberOf": b.get("member_of"),
        }
        return {k: v for k, v in ld.items() if v not in (None, [], "")}

    def breadcrumb_ld(self, slug, crumbs):
        if len(crumbs) < 2:
            return None
        items = []
        for i, (name, href) in enumerate(crumbs, 1):
            target = self.href_to_slug(href) if href else slug
            items.append({"@type": "ListItem", "position": i, "name": html.unescape(name), "item": self.url(target)})
        return {"@type": "BreadcrumbList", "@id": self.url(slug) + "#breadcrumb", "itemListElement": items}

    def page_ld(self, slug, p, crumbs, image, faqs=()):
        graph = []
        kind = p.get("schema")
        page_type = {"AboutPage": "AboutPage", "ContactPage": "ContactPage", "CollectionPage": "CollectionPage",
                     "ProfilePage": "ProfilePage"}.get(kind, "WebPage")
        if kind == "Person":
            page_type = "ProfilePage"
        webpage = {
            "@type": page_type, "@id": self.url(slug) + "#webpage", "url": self.url(slug),
            "name": p["title"], "description": p["description"], "inLanguage": "en-US",
            "isPartOf": {"@type": "WebSite", "@id": self.base + "/#website", "name": self.site["name"], "url": self.base + "/"},
            "about": {"@id": self.biz_id},
            "primaryImageOfPage": {"@type": "ImageObject", "url": image},
        }
        bc = self.breadcrumb_ld(slug, crumbs)
        if bc:
            webpage["breadcrumb"] = {"@id": bc["@id"]}
        graph.append(webpage)
        if bc:
            graph.append(bc)
        if p.get("include_business") or slug == "index":
            graph.append(self.business_ld())
        if kind == "Course":
            c = p.get("course", {})
            course = {
                "@type": "Course", "@id": self.url(slug) + "#course",
                "name": c.get("name") or p["title"].split("|")[0].strip(),
                "description": p["description"],
                "provider": {"@type": "Organization", "@id": self.biz_id, "name": self.biz["name"], "sameAs": self.base + "/"},
                "url": self.url(slug),
                "image": image,
            }
            for k in ("educationalCredentialAwarded", "coursePrerequisites", "timeRequired"):
                if c.get(k):
                    course[k] = c[k]
            graph.append(course)
        clean = lambda t: " ".join(t.split())
        qa = [(clean(q), clean(a)) for q, a in faqs if clean(q) and clean(a)]
        if qa:
            graph.append({
                "@type": "FAQPage", "@id": self.url(slug) + "#faq", "url": self.url(slug),
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa],
            })
        if kind == "Person":
            per = p.get("person", {})
            person = {
                "@type": "Person", "@id": self.url(slug) + "#person",
                "name": per.get("name"), "jobTitle": per.get("jobTitle"),
                "description": p["description"], "image": image, "url": self.url(slug),
                "worksFor": {"@id": self.biz_id},
                "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": c} for c in per.get("credentials", [])],
                "knowsAbout": ["Scuba diving", "PADI scuba instruction"],
            }
            graph.append({k: v for k, v in person.items() if v not in (None, [], "")})
            webpage["mainEntity"] = {"@id": person["@id"]}
        return {"@context": "https://schema.org", "@graph": graph}

    # <head> block --------------------------------------------------------
    def head_block(self, slug, p, crumbs, faqs=()):
        s = self.site
        img_rel = p.get("image") or s["default_image"]
        image = self.img_url(img_rel)
        w_h = image_size(os.path.join(SITE, img_rel))
        robots = "noindex, follow" if p.get("noindex") else "index, follow, max-image-preview:large"
        lines = [
            f"<title>{esc(p['title'])}</title>",
            f'<meta name="description" content="{esc(p["description"])}">',
            f'<meta name="robots" content="{robots}">',
            f'<link rel="canonical" href="{self.url(slug)}">',
            f'<meta property="og:type" content="{"website" if slug == "index" else ("profile" if p.get("schema") == "Person" else "article")}">',
            f'<meta property="og:site_name" content="{esc(s["name"])}">',
            f'<meta property="og:title" content="{esc(p.get("og_title") or p["title"])}">',
            f'<meta property="og:description" content="{esc(p["description"])}">',
            f'<meta property="og:url" content="{self.url(slug)}">',
            f'<meta property="og:image" content="{image}">',
        ]
        if w_h:
            lines += [f'<meta property="og:image:width" content="{w_h[0]}">', f'<meta property="og:image:height" content="{w_h[1]}">']
        lines += [
            f'<meta property="og:locale" content="{s.get("locale", "en_US")}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="theme-color" content="{s.get("theme_color", "#0b2f4a")}">',
            '<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">',
            '<link rel="apple-touch-icon" href="images/apple-touch-icon.png">',
        ]
        if s.get("geo_meta", True):
            g = self.biz["geo"]
            a = self.biz["address"]
            lines += [
                f'<meta name="geo.region" content="US-{a["addressRegion"]}">',
                f'<meta name="geo.placename" content="{esc(a["addressLocality"])}">',
                f'<meta name="geo.position" content="{g["latitude"]};{g["longitude"]}">',
            ]
        ver = s.get("verification", {})
        if ver.get("google"):
            lines.append(f'<meta name="google-site-verification" content="{esc(ver["google"])}">')
        if ver.get("bing"):
            lines.append(f'<meta name="msvalidate.01" content="{esc(ver["bing"])}">')
        an = s.get("analytics", {})
        gtm = an.get("gtm_container_id")
        if gtm:
            # Google Tag Manager container. Analytics and any other tags are set up inside
            # tagmanager.google.com, not here.
            lines += [
                f'<script async src="https://www.googletagmanager.com/gtm.js?id={esc(gtm)}"></script>',
                "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
                "gtag('js',new Date());</script>",
            ]
        ga = an.get("ga4_measurement_id")
        if ga:
            lines += [
                f'<script async src="https://www.googletagmanager.com/gtag/js?id={esc(ga)}"></script>',
                "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
                f"gtag('js',new Date());gtag('config','{esc(ga)}');</script>",
            ]
        ld = json.dumps(self.page_ld(slug, p, crumbs, image, faqs), ensure_ascii=False, separators=(",", ":"))
        ld = ld.replace("</", "<\\/")
        lines.append('<script type="application/ld+json">' + ld + "</script>")
        return "\n".join(lines)


# ---------------------------------------------------------------- outputs
def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def is_stub(path):
    """True for the small redirect pages this script generates."""
    with open(path, encoding="utf-8") as f:
        return STUB_MARK in f.read(300)


def last_changed(path):
    """Date of the last git commit that touched the file (file time if uncommitted)."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", os.path.basename(path)],
                             cwd=os.path.dirname(path), capture_output=True, text=True, timeout=10)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", os.path.basename(path)],
                               cwd=os.path.dirname(path), capture_output=True, text=True, timeout=10)
        if out.returncode == 0 and out.stdout.strip() and not dirty.stdout.strip():
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()


def sitemap(seo, slugs):
    rows = []
    for slug in slugs:
        p = seo.pages.get(slug)
        if not p or p.get("noindex"):
            continue
        lastmod = p.get("lastmod") or last_changed(os.path.join(SITE, slug + ".html"))
        rows.append(
            f"  <url><loc>{seo.url(slug)}</loc><lastmod>{lastmod}</lastmod>"
            f"<priority>{p.get('priority', 0.5)}</priority></url>"
        )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def robots(seo):
    extra = "\n".join(seo.site.get("robots_extra", []))
    return f"User-agent: *\nAllow: /\n{extra}\n\nSitemap: {seo.base}/sitemap.xml\n".replace("\n\n\n", "\n\n")


def redirects_netlify(seo, redirects):
    out = ["# Generated by _scripts/apply_seo.py from _seo/seo.json. Netlify + Cloudflare Pages.",
           "# Old GoDaddy URLs -> new pages (301 keeps search rankings)."]
    for old, new in redirects.items():
        out.append(f"{old:40} {new:45} 301")
    return "\n".join(out) + "\n"


def htaccess(seo, redirects):
    out = ["# Generated by _scripts/apply_seo.py from _seo/seo.json (Apache / cPanel hosting).",
           "Options -MultiViews", "RewriteEngine On", "",
           "# Force https and drop www",
           "RewriteCond %{HTTPS} off [OR]", "RewriteCond %{HTTP_HOST} ^www\\. [NC]",
           f"RewriteRule ^ {seo.base}%{{REQUEST_URI}} [L,R=301]", "",
           "# Old GoDaddy URLs -> new pages"]
    for old, new in redirects.items():
        out.append(f"RewriteRule ^{re.escape(old.lstrip('/'))}/?$ {new} [L,R=301]")
    out += ["", "# /page.html -> /page (one canonical URL per page)",
            "RewriteCond %{THE_REQUEST} \\s/+([^.\\s?]+)\\.html[\\s?] [NC]",
            "RewriteRule ^ /%1 [L,R=301]",
            "RewriteCond %{THE_REQUEST} \\s/+index(\\.html)?[\\s?] [NC]",
            "RewriteRule ^ / [L,R=301]", "",
            "# Serve /page from page.html",
            "RewriteCond %{REQUEST_FILENAME} !-f", "RewriteCond %{REQUEST_FILENAME} !-d",
            "RewriteCond %{REQUEST_FILENAME}.html -f", "RewriteRule ^(.+?)/?$ $1.html [L]", "",
            "ErrorDocument 404 /404.html", "",
            "<IfModule mod_expires.c>", "  ExpiresActive On",
            '  ExpiresByType image/jpeg "access plus 1 year"', '  ExpiresByType image/png "access plus 1 year"',
            '  ExpiresByType text/css "access plus 1 week"', '  ExpiresByType application/javascript "access plus 1 week"',
            "</IfModule>"]
    return "\n".join(out) + "\n"


def redirect_stub(seo, new):
    target = seo.base + new if new.startswith("/") else new
    if seo.site.get("clean_urls", True):
        rel = "./" if new == "/" else new.lstrip("/")
    else:
        rel = "index.html" if new == "/" else new.lstrip("/") + ".html"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">{STUB_MARK}'
            f'<link rel="canonical" href="{target}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={rel}"></head>'
            f'<body><p>This page moved to <a href="{rel}">{target}</a>.</p></body></html>\n')


# ---------------------------------------------------------------- main
def main():
    check_only = "--check" in sys.argv
    cfg = load_json(CONFIG)
    seo = SEO(cfg)
    redirects = cfg.get("redirects", {})
    files = sorted(f for f in os.listdir(SITE)
                   if f.endswith(".html") and not is_stub(os.path.join(SITE, f)))
    slugs = [f[:-5] for f in files]
    warn = []
    scans = {}
    inbound = {s: 0 for s in slugs}

    for slug in slugs:
        path = os.path.join(SITE, slug + ".html")
        with open(path, encoding="utf-8") as f:
            doc = f.read()
        body = doc.split("<main", 1)[-1]
        scan = PageScan()
        scan.feed(body.split("</main>", 1)[0])
        scans[slug] = scan
        # inbound links from the whole page (incl. header/footer)
        full = PageScan()
        full.feed(doc)
        for h in full.links:
            t = seo.href_to_slug(h)
            if t is None:
                continue
            if t not in inbound and not h.startswith(("http", "#", "//")):
                warn.append(f"{slug}: broken link -> {h}")
            elif h.split("#")[0].endswith(".html") and not h.startswith(("http", "//")):
                warn.append(f"{slug}: link to {h} should be the clean address "
                            f"{'/' if t == 'index' else '/' + t} (matches the canonical URL Google indexes)")
            elif t != slug and t in inbound:
                inbound[t] += 1

        p = seo.pages.get(slug)
        if not p:
            warn.append(f"{slug}: not in seo.json (no title/description)")
            continue
        if not check_only:
            block = seo.head_block(slug, p, scan.crumbs, scan.faqs)
            new, n = re.subn(r"(<!-- SEO:BEGIN[^>]*-->)(.*?)(<!-- SEO:END -->)",
                             lambda m: m.group(1) + "\n" + block + "\n" + m.group(3), doc, flags=re.S)
            if not n:
                warn.append(f"{slug}: no SEO:BEGIN/SEO:END markers in <head>")
            elif new != doc:
                write(path, new)

    # audit -------------------------------------------------------------
    titles, descs = {}, {}
    for slug, p in seo.pages.items():
        if slug not in scans:
            warn.append(f"seo.json has '{slug}' but {slug}.html does not exist")
            continue
        t, d = p.get("title", ""), p.get("description", "")
        if not (TITLE_MIN <= len(t) <= TITLE_MAX):
            warn.append(f"{slug}: title is {len(t)} chars (aim {TITLE_MIN}-{TITLE_MAX}): {t}")
        if not (DESC_MIN <= len(d) <= DESC_MAX):
            warn.append(f"{slug}: description is {len(d)} chars (aim {DESC_MIN}-{DESC_MAX})")
        titles.setdefault(t, []).append(slug)
        descs.setdefault(d, []).append(slug)
        s = scans[slug]
        if len(s.h1) != 1:
            warn.append(f"{slug}: has {len(s.h1)} <h1> tags (want exactly 1)")
        for im in s.imgs:
            if im.get("alt") is None:
                warn.append(f"{slug}: image without alt text: {im.get('src')}")
        if inbound.get(slug, 0) == 0 and slug not in ("index", "404"):
            warn.append(f"{slug}: no other page links here (orphan page)")
    an = seo.site.get("analytics", {})
    if an.get("gtm_container_id") and not re.fullmatch(r"GTM-[A-Z0-9]+", an["gtm_container_id"]):
        warn.append(f"analytics.gtm_container_id should look like GTM-XXXXXXX, not {an['gtm_container_id']}")
    if an.get("ga4_measurement_id") and not re.fullmatch(r"G-[A-Z0-9]+", an["ga4_measurement_id"]):
        warn.append(f"analytics.ga4_measurement_id should look like G-XXXXXXX, not {an['ga4_measurement_id']}")
    if an.get("gtm_container_id") and an.get("ga4_measurement_id"):
        warn.append("both gtm_container_id and ga4_measurement_id are set: if Analytics is also set up inside "
                    "Tag Manager, every visit is counted twice. Use one or the other")
    for t, ss in titles.items():
        if len(ss) > 1:
            warn.append(f"duplicate title on {', '.join(ss)}: {t}")
    for d, ss in descs.items():
        if len(ss) > 1:
            warn.append(f"duplicate description on {', '.join(ss)}")

    if not check_only:
        write(os.path.join(SITE, "sitemap.xml"), sitemap(seo, slugs))
        write(os.path.join(SITE, "robots.txt"), robots(seo))
        write(os.path.join(SITE, "_redirects"), redirects_netlify(seo, redirects))
        write(os.path.join(SITE, ".htaccess"), htaccess(seo, redirects))
        for old, new in redirects.items():
            stub = os.path.join(SITE, old.strip("/") + ".html")
            if seo.site.get("redirect_stubs"):
                if os.path.exists(stub) and not is_stub(stub):
                    warn.append(f"redirect {old} would overwrite a real page; skipped")
                    continue
                write(stub, redirect_stub(seo, new))
            elif os.path.exists(stub) and is_stub(stub):
                os.remove(stub)

    indexed = sum(1 for s in slugs if s in seo.pages and not seo.pages[s].get("noindex"))
    print(f"{'Checked' if check_only else 'Applied SEO to'} {len(slugs)} pages "
          f"({indexed} in sitemap, {len(redirects)} redirects).")
    if warn:
        print(f"\n{len(warn)} things to look at:")
        for w in warn:
            print("  -", w)
    else:
        print("Audit: no problems found.")
    return 1 if (warn and check_only) else 0


if __name__ == "__main__":
    sys.exit(main())

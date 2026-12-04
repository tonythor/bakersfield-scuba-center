# Bakersfield Scuba Center website. Run these from this folder.
#
#   make build    refresh header/footer on every page, then apply SEO   <- run before every commit
#   make layout   copy _layout/header.html + footer.html into every page
#   make seo      apply _seo/seo.json (titles, Google data, sitemap, redirects) + audit
#   make check    audit only (broken links, missing titles...); changes nothing
#   make serve    preview at http://localhost:8000
#   make photo FILE=~/Desktop/IMG_1234.jpg NAME=catalina-kelp-dive
#                 resize, compress and strip location data from a photo into images/

PY ?= python3

build: layout seo

layout:
	$(PY) _scripts/sync_layout.py

seo:
	$(PY) _scripts/apply_seo.py

check:
	$(PY) _scripts/apply_seo.py --check

serve:
	$(PY) _scripts/serve.py 8000

photo:
	@test -n "$(FILE)" -a -n "$(NAME)" || { echo 'usage: make photo FILE=path/to/photo.jpg NAME=short-descriptive-name'; exit 1; }
	@command -v magick >/dev/null || { echo 'needs ImageMagick: brew install imagemagick'; exit 1; }
	magick "$(FILE)" -auto-orient -resize '1600x1600>' -strip -sampling-factor 4:2:0 -quality 80 -interlace Plane "images/$(NAME).jpg"
	@echo "Saved images/$(NAME).jpg. Use it as <img src=\"images/$(NAME).jpg\" alt=\"describe the photo\">, then run make build."

.PHONY: build layout seo check serve photo

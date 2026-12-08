#!/bin/bash
# Build a standalone, shareable copy of the Roman commissioning page.
#   Output: Roman_commissioning/dist/Roman_commissioning.zip
# Recipients unzip it and double-click index.html (needs internet only for the
# zoom-viewer library and the web font). Rerun after editing index.html.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SITE="$(dirname "$HERE")"
OUT="$HERE/dist/Roman_commissioning"

# Re-apply the site styling to every footprint map (no-op if already applied)
for f in "$HERE"/roman_comm_footprint_*.html; do python3 "$HERE/embed_patch.py" "$f"; done

rm -rf "$HERE/dist"; mkdir -p "$OUT/assets/css/images"

# Theme files the page actually uses
cp "$SITE"/assets/css/{main,publications,noscript,fontawesome-all.min}.css "$OUT/assets/css/"
cp "$SITE"/assets/css/images/*.svg "$OUT/assets/css/images/" 2>/dev/null || true
cp -R "$SITE/assets/webfonts" "$OUT/assets/"
mkdir -p "$OUT/assets/js"
cp "$SITE"/assets/js/{jquery.min,jquery.scrollex.min,jquery.scrolly.min,browser.min,breakpoints.min,util,main}.js "$OUT/assets/js/"

# Content (not the 1 GB source PNG — the tiles replace it)
cp "$HERE"/{strong_lensing,deep_sky,Dropout_web,imcom_vs_drizzle,stronglensing_imcom_drizzle,firstlook_overview}.png "$HERE"/roman_comm_footprint_*.html "$OUT/"
mkdir -p "$OUT/mosaic"; cp -R "$HERE/mosaic/mosaic_files" "$OUT/mosaic/"

# Page: no site header/menu, local assets, no analytics
python3 - "$HERE/index.html" "$OUT/index.html" <<'EOF'
import re, sys
s = open(sys.argv[1]).read()
# Standalone page: drop the site header (name + Menu side panel)
s, n = re.subn(r'\s*<!-- Header -->\s*<header id="header">.*?</header>', '', s, flags=re.S)
assert n == 1, 'site header not found'
s = s.replace('../Roman_commissioning/', 'index.html')
s = s.replace('"../assets/docs/', '"https://chunhaoto.com/assets/docs/')
s = s.replace('"../assets/', '"assets/')
s = re.sub(r'href="\.\./(index\.html[^"]*|interactive\.html)"', r'href="https://chunhaoto.com/\1"', s)
s = re.sub(r'\s*<!-- Google Analytics -->.*?</script>\s*<script>.*?</script>', '', s, flags=re.S)
assert '../' not in s, 'unrewritten relative link'
open(sys.argv[2], 'w').write(s)
EOF

find "$OUT" -name .DS_Store -delete
(cd "$HERE/dist" && zip -qrX Roman_commissioning.zip Roman_commissioning)
du -sh "$HERE/dist/Roman_commissioning.zip"

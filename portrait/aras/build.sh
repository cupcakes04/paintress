#!/usr/bin/env bash
# Rebuild the self-contained Aras showcase from canvas/aras-showcase.
# Output: web/ (bundled player + only the assets it needs), video/ (trailers), posters/.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; job="$here/../../canvas/aras-showcase"
rm -rf "$here/web" && mkdir -p "$here/web/fonts" "$here/web/models" "$here/web/audio" "$here/video" "$here/posters"
( cd "$job/src" && npx --yes esbuild main.js --bundle --format=esm --minify --outfile="$here/web/app.js" --log-level=warning )
cp "$job"/src/fonts/*.ttf "$job"/src/fonts/OFL-*.txt "$job"/src/fonts/SOURCES.md "$here/web/fonts/"
cp "$job/assets/models/aras_rider.glb" "$here/web/models/"
for m in aras_mix aras_mix_highway; do ffmpeg -v error -y -i "$job/assets/audio/$m.wav" -c:a libmp3lame -b:a 160k "$here/web/audio/$m.mp3"; done
sed -e 's#<script type="importmap">#<script>window.ARAS_ASSETS = "./"; window.ARAS_AUDIO_EXT = "mp3";</script>\n<!--#' \
    -e 's#^</script>$#-->#' -e 's#src="./main.js"#src="./app.js"#' "$job/src/index.html" > "$here/web/index.html"
cp "$job/out/aras_trailer.mp4" "$job/out/aras_trailer_nobgm.mp4" "$here/video/"
for t in 15.80 18.60 20.60 24.60 28.60; do cp "$job/out/keyframes/t$t.png" "$here/posters/city_t$t.png" 2>/dev/null || true; done
for t in 18.60 24.60; do cp "$job/out/highway/t$t.png" "$here/posters/highway_t$t.png" 2>/dev/null || true; done
for f in "$here"/posters/*.png; do ffmpeg -v error -y -i "$f" -vf scale=1280:-1 -q:v 3 "${f%.png}.jpg" && rm "$f"; done
du -sh "$here/web" "$here/video" "$here/posters"

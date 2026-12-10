#!/usr/bin/env bash
# Rebuild every generated image in assets/ from its source script.
#
# Fetches the fonts the scripts need (SIL Open Font License, from
# github.com/google/fonts) into a cache folder, then runs the four
# generators. Needs Python 3 with Pillow and NumPy, and curl.
#
# usage, from the repository root:
#     bash assets/src/build_assets.sh            # fonts cached in .fonts/
#     FONT_DIR=/some/dir bash assets/src/build_assets.sh
set -euo pipefail

cd "$(dirname "$0")/../.."
FONT_DIR="${FONT_DIR:-.fonts}"
BASE="https://raw.githubusercontent.com/google/fonts/main/ofl"
mkdir -p "$FONT_DIR"

fetch() { # fetch SAVED_NAME URL_PATH
  [ -s "$FONT_DIR/$1" ] && return
  echo "fetching $1"
  curl -fsSL -o "$FONT_DIR/$1" "$BASE/$2"
}
fetch InstrumentSerif-Regular.ttf instrumentserif/InstrumentSerif-Regular.ttf
fetch IBMPlexMono-Regular.ttf     ibmplexmono/IBMPlexMono-Regular.ttf
fetch IBMPlexMono-Medium.ttf      ibmplexmono/IBMPlexMono-Medium.ttf
fetch IBMPlexSans-VF.ttf          "ibmplexsans/IBMPlexSans%5Bwdth,wght%5D.ttf"
fetch SpaceGrotesk-VF.ttf         "spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf"

python assets/src/cards.py "$FONT_DIR" assets
python assets/src/animations.py assets
python assets/src/banner_gif.py "$FONT_DIR" assets/banner/banner.gif
python assets/src/donut_gif.py "$FONT_DIR" assets/ui/donut.gif

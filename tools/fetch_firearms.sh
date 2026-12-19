#!/usr/bin/env bash
# Downloads The Free Firearm Sound Library (CC0, OpenGameArt) and keeps the handgun recordings as short MP3s.
set -euo pipefail
command -v 7z >/dev/null || sudo apt-get install -y p7zip-full >/dev/null
curl -fsSL -o lib.7z "https://opengameart.org/sites/default/files/Prepared%20SFX%20Library.7z"
7z x lib.7z -olib >/dev/null
mkdir -p assets/lib
find lib -type f | sed 's#^lib/##' | sort > assets/lib/index.txt
for d in "1911" "1917" "Bersa" "CD" "Ruger Mark III" "Ruger Single Six" "Smith & Wesson 642" "Walther PPQ"; do
  for f in "lib/Prepared SFX Library/$d"/*.wav; do
    n=$(echo "$d-$(basename "$f" .wav)" | sed 's#[^A-Za-z0-9._-]#_#g'); ffmpeg -v error -y -i "$f" -t 3 -ac 1 -b:a 128k "assets/lib/$n.mp3"
  done
done
cp "lib/Prepared SFX Library/Prepared Master Sheet.csv" assets/lib/master.csv || true
ls assets/lib

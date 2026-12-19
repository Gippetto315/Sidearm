#!/usr/bin/env bash
# Downloads The Free Firearm Sound Library (CC0, OpenGameArt) and keeps the handgun recordings as short MP3s.
set -euo pipefail
command -v 7z >/dev/null || sudo apt-get install -y p7zip-full >/dev/null
curl -fsSL -o lib.7z "https://opengameart.org/sites/default/files/Prepared%20SFX%20Library.7z"
7z x lib.7z -olib >/dev/null
mkdir -p assets/lib
find lib -type f | sed 's#^lib/##' | sort > assets/lib/index.txt
find lib -type f \( -iname '*.wav' -o -iname '*.mp3' -o -iname '*.ogg' -o -iname '*.flac' \) \
 | grep -iE 'pistol|handgun|revolver|glock|1911|beretta|m9|357|44|magnum|desert|eagle|9mm|45|colt|wesson|s&w|sig|usp|ruger|taurus|walther|cz|makarov|tokarev|luger|single|shot' \
 | head -250 | while read -r f; do
   n=$(echo "${f#lib/}" | sed 's#[^A-Za-z0-9._-]#_#g'); ffmpeg -v error -y -i "$f" -t 3 -ac 1 -b:a 128k "assets/lib/${n%.*}.mp3" || true
 done
ls assets/lib | wc -l

# Downloads free (CC0 / public domain / Creative Commons) gun photos from Wikimedia Commons
# and CC0 sounds from BigSoundBank into assets/, and records credits in assets/credits.json.
import json, os, re, urllib.parse, urllib.request
UA = {"User-Agent": "SidearmGame/1.0 (github.com/Gippetto315/Sidearm)"}
os.makedirs("assets/photos", exist_ok=True); os.makedirs("assets/sounds", exist_ok=True)
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
PHOTOS = {
 "m9": ["Beretta M9 pistol", "Beretta 92FS"],
 "glock": ["Glock 17 pistol", "Glock 19 pistol"],
 "m1911": ["M1911A1 pistol", "Colt M1911"],
 "r686": ["Smith Wesson Model 686 revolver", "357 Magnum revolver"],
 "deagle": ["Desert Eagle pistol", "IMI Desert Eagle"],
 "m29": ["Smith Wesson Model 29", "44 Magnum revolver"],
 "raygun": ["toy ray gun", "space gun toy"],
 "water": ["water pistol toy", "water gun"],
 "capgun": ["cap gun toy", "toy cap pistol"],
}
OK = re.compile(r"public domain|cc0|cc[- ]by", re.I)
credits = {}
for key, queries in PHOTOS.items():
    found = []
    for q in queries:
        api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
            "gsrsearch": q, "gsrlimit": 12, "prop": "imageinfo",
            "iiprop": "url|extmetadata|mime", "iiurlwidth": 900})
        try: pages = json.loads(get(api)).get("query", {}).get("pages", {})
        except Exception as e: print("search failed", q, e); continue
        for p in sorted(pages.values(), key=lambda p: p.get("index", 99)):
            ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
            lic = md.get("LicenseShortName", {}).get("value", "")
            if ii.get("mime") not in ("image/jpeg", "image/png") or not OK.search(lic): continue
            found.append((p["title"], ii.get("thumburl") or ii["url"], lic,
                re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip(), ii.get("descriptionurl")))
        if len(found) >= 4: break
    for i, (title, url, lic, artist, page) in enumerate(found[:4]):
        ext = ".png" if url.lower().endswith(".png") else ".jpg"
        name = f"assets/photos/{key}-{i}{ext}"
        try: open(name, "wb").write(get(url))
        except Exception as e: print("download failed", url, e); continue
        credits[name] = {"title": title, "license": lic, "artist": artist, "source": page}
        print(name, title, lic)
SOUNDS = {"0437": "9mm shot", "0438": ".357 shot", "2853": "rifle shot 1", "2854": "rifle shot 2",
 "0397": "magnum shot", "0614": "blaster 1", "1758": "blaster 2", "0324": "water gun 1", "0325": "water gun 2",
 "1997": "firecracker gun 1", "1998": "firecracker gun 2", "1984": "pistol cocking 1", "1985": "pistol cocking 2",
 "1988": "gun loading 1", "1989": "gun loading 2", "1992": "cocking hammer", "1355": "9mm case on concrete 1",
 "1356": "9mm case on concrete 2", "1357": "9mm case on concrete 3"}
for sid, what in SOUNDS.items():
    try:
        open(f"assets/sounds/{sid}.mp3", "wb").write(get(f"https://bigsoundbank.com/UPLOAD/mp3/{sid}.mp3"))
        credits[f"assets/sounds/{sid}.mp3"] = {"title": what, "license": "CC0", "artist": "Joseph Sardin, BigSoundBank.com", "source": f"https://bigsoundbank.com/sound-{sid}.html"}
        print("sound", sid)
    except Exception as e: print("sound failed", sid, e)
json.dump(credits, open("assets/credits.json", "w"), indent=1)

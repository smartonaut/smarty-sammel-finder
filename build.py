#!/usr/bin/env python3
"""build.py — baut die Erweiterung fuer alle Browser aus einer Hash-Liste.

Quelle der Wahrheit ist collectibles.txt (ein SHA1 pro Zeile, # = Kommentar).
Erzeugt:

  ext/rules.json            statische Regeln (aus collectibles.txt)
  ext/manifest.json         Chromium-Fassung (Chrome, Edge, Brave, Opera, Vivaldi)
  ext/manifest.firefox.json Firefox-Fassung (Event-Page statt Service-Worker)
  dist/<flavor>/...         Installationsordner je Browserfamilie
  dist/*.zip                Pakete fuer Store-Upload bzw. Selbstinstallation

Aufruf:
  python3 build.py                 # bauen, Version um 1 erhoehen
  python3 build.py --version 1.0.0 # Version fest setzen
  python3 build.py --check         # nur zaehlen, nichts schreiben
"""
import json
import os
import re
import shutil
import sys
import zipfile

BASE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.join(BASE, "ext")
DIST = os.path.join(BASE, "dist")
SRC = os.path.join(BASE, "collectibles.txt")

NAME = "Smarty Sammel Finder"
SHORT_NAME = "SmaSamFin"  # Kurzform fuer Symbolleiste und Stores
DESCRIPTION = ("Smarty Sammel Finder markiert Sammelobjekte (Faesser, Kraeuter, Vogelscheuchen, Banner, "
               "Zuckerstangen u.a.) in Die Siedler Online. Rein clientseitig: es werden "
               "nur Bild-Anfragen des eigenen Browsers auf ein Marker-Bild umgebogen.")
HOSTS = ["https://www.diesiedleronline.de/*", "http://192.168.1.238/*"]
# resources, die xmlhttprequest/image/other abdeckt; main_frame bewusst NICHT
TYPES = ["xmlhttprequest", "image", "other"]
GECKO_ID = "sammel-finder@smarty.tips"
EXCLUDE = {"_metadata", "marker_stern_alt.png", "manifest.firefox.json"}


def hashes(path=SRC):
    out, seen = [], set()
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        line = line.split("#")[0].strip()
        if re.fullmatch(r"[0-9a-f]{40}", line) and line not in seen:
            seen.add(line)
            out.append(line)
    return out


def rules_for(hs):
    return [{
        "id": i,
        "priority": 1,
        "condition": {
            "urlFilter": "/GFX_HASHED/building_lib/%s.png" % h,
            "resourceTypes": TYPES,
        },
        "action": {"type": "redirect", "redirect": {"extensionPath": "/marker.png"}},
    } for i, h in enumerate(hs, 1)]


def base_manifest(version):
    return {
        "manifest_version": 3,
        "name": NAME,
        "short_name": SHORT_NAME,
        "version": version,
        "description": DESCRIPTION,
        "icons": {"48": "icon-48.png", "128": "icon-128.png"},
        "action": {
            "default_title": NAME,
            "default_popup": "popup.html",
            "default_icon": {"48": "icon-48.png", "128": "icon-128.png"},
        },
        "permissions": ["declarativeNetRequest", "storage"],
        "host_permissions": HOSTS,
        "web_accessible_resources": [{
            "resources": ["marker.png"],
            "matches": HOSTS,
        }],
        "declarative_net_request": {
            "rule_resources": [{
                "id": "ruleset1",
                "enabled": True,
                "path": "rules.json",
            }],
        },
    }


def chromium_manifest(version):
    m = base_manifest(version)
    m["minimum_chrome_version"] = "88"
    m["background"] = {"service_worker": "bg.js"}
    return m


def firefox_manifest(version):
    m = base_manifest(version)
    m["browser_specific_settings"] = {
        "gecko": {
            "id": GECKO_ID,
            "strict_min_version": "115.0",
            # AMO verlangt die Angabe kuenftig; die Erweiterung sammelt nichts.
            "data_collection_permissions": {"required": ["none"]},
        },
    }
    m["background"] = {"scripts": ["bg.js"]}
    return m


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def copy_ext(target, manifest):
    if os.path.isdir(target):
        shutil.rmtree(target)
    os.makedirs(target)
    for entry in sorted(os.listdir(EXT)):
        if entry in EXCLUDE or entry.startswith("."):
            continue
        src = os.path.join(EXT, entry)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(target, entry))
    write_json(os.path.join(target, "manifest.json"), manifest)


def zip_dir(src, out):
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _dirs, files in os.walk(src):
            for f in sorted(files):
                full = os.path.join(root, f)
                zf.write(full, os.path.relpath(full, src))
    return os.path.getsize(out)


def current_version():
    p = os.path.join(EXT, "manifest.json")
    try:
        return json.load(open(p, encoding="utf-8")).get("version", "0.9.0")
    except Exception:
        return "0.9.0"


def next_version():
    parts = [int(x) for x in current_version().split(".")]
    while len(parts) < 3:
        parts.append(0)
    parts[-1] += 1
    return ".".join(str(x) for x in parts)


def main():
    hs = hashes()
    if "--check" in sys.argv:
        print("collectibles.txt: %d Hashes" % len(hs))
        return
    if not hs:
        sys.exit("collectibles.txt fehlt oder ist leer")

    version = sys.argv[sys.argv.index("--version") + 1] if "--version" in sys.argv else next_version()

    cr = chromium_manifest(version)
    ff = firefox_manifest(version)
    write_json(os.path.join(EXT, "manifest.json"), cr)
    write_json(os.path.join(EXT, "manifest.firefox.json"), ff)
    write_json(os.path.join(EXT, "rules.json"), rules_for(hs))

    os.makedirs(DIST, exist_ok=True)
    copy_ext(os.path.join(DIST, "chromium"), cr)
    copy_ext(os.path.join(DIST, "firefox"), ff)

    slug = "smarty-sammel-finder-%s" % version
    sizes = {
        "chromium": zip_dir(os.path.join(DIST, "chromium"),
                            os.path.join(DIST, slug + "-chromium.zip")),
        "firefox": zip_dir(os.path.join(DIST, "firefox"),
                           os.path.join(DIST, slug + "-firefox.zip")),
    }
    print("Version %s | %d Regeln | Pakete: %s" % (
        version, len(hs),
        ", ".join("%s %.0f kB" % (k, v / 1024) for k, v in sizes.items())))


if __name__ == "__main__":
    main()

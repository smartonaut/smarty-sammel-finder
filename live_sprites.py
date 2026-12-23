#!/usr/bin/env python3
"""live_sprites.py — welche building_lib-PNGs hat das laufende Spiel geladen?

Liest die Performance-Eintraege des Spiel-Tabs, zieht die bereits bekannten
Sammel-Hashes aus collectibles.txt ab und laedt den Rest nach candidates_diff/.

Aufruf: python3 live_sprites.py [port]
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import cdp  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(BASE, "candidates_diff")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 9233

JS = """(function(){var s=new Set();
  performance.getEntriesByType('resource').forEach(function(r){
    var m=r.name.match(/building_lib\\/([0-9a-f]{40})\\.png/); if(m) s.add(m[1]);});
  return Array.from(s);})()"""


def known():
    out = set()
    for line in open(os.path.join(BASE, "collectibles.txt"), encoding="utf-8"):
        line = line.split("#")[0].strip()
        if re.fullmatch(r"[0-9a-f]{40}", line):
            out.add(line)
    return out


def main():
    c, page = cdp.connect(PORT)
    print("Tab:", page.get("title"), "|", page.get("url")[:60])
    loaded = c.eval(JS) or []
    k = known()
    diff = [h for h in sorted(loaded) if h not in k]
    print("geladen: %d | bekannt: %d | Kandidaten: %d" % (len(loaded), len(k), len(diff)))
    os.makedirs(OUTDIR, exist_ok=True)
    got, failed = 0, 0
    for h in diff:
        p = os.path.join(OUTDIR, h + ".png")
        if os.path.exists(p) and os.path.getsize(p) > 100:
            got += 1
            continue
        url = "https://www.diesiedleronline.de/frontend/GFX_HASHED/building_lib/%s.png" % h
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "curl/8"})
            data = urllib.request.urlopen(req, timeout=15).read()
            open(p, "wb").write(data)
            got += 1
        except Exception:
            failed += 1
        time.sleep(0.02)
    print("heruntergeladen: %d | fehlgeschlagen: %d -> %s" % (got, failed, OUTDIR))


if __name__ == "__main__":
    main()

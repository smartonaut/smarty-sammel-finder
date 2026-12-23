#!/usr/bin/env python3
"""test_ext.py — Ende-zu-Ende-Test der gebauten Erweiterung.

Startet selbst keinen Browser. Erwartet einen Chromium-Browser (Chrome, Edge,
Brave, Opera, Vivaldi) mit

    --load-extension=<projekt>/dist/chromium --remote-debugging-port=9289

Der Test oeffnet eine Seite auf der Spiel-Domain und laedt dort im Seitenkontext
zwei Sprites:
  * einen Hash aus collectibles.txt  -> MUSS marker.png liefern
  * einen bekannten Nicht-Sammel-Hash -> MUSS das echte Sprite liefern

Aufruf: python3 test_ext.py [port] [--ext ext|dist/chromium]
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import cdp  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 9289
EXT_DIR = os.path.join(BASE, sys.argv[sys.argv.index("--ext") + 1]) if "--ext" in sys.argv \
    else os.path.join(BASE, "dist", "chromium")
ORIGIN_PAGE = "https://www.diesiedleronline.de/de/spielen"
CONTROL = "70f3396b618644a2b525be39c8da046681ad59cc"  # existiert, ist kein Sammelobjekt (4626 B)


def first_hash():
    for line in open(os.path.join(BASE, "collectibles.txt"), encoding="utf-8"):
        line = line.split("#")[0].strip()
        if len(line) == 40:
            return line
    raise SystemExit("collectibles.txt ist leer")


def main():
    marker = os.path.getsize(os.path.join(EXT_DIR, "marker.png"))
    target = first_hash()
    c, page = cdp.connect(PORT)
    c.call("Page.enable", {})
    if "diesiedleronline" not in page.get("url", ""):
        c.call("Page.navigate", {"url": ORIGIN_PAGE})
        time.sleep(8)
    js = """(async function(){var out={};for (const [k,h] of Object.entries(%s)){
      try{var r=await fetch('https://www.diesiedleronline.de/frontend/GFX_HASHED/building_lib/'+h+'.png',{cache:'reload'});
      var b=await r.blob();out[k]={status:r.status,size:b.size,type:b.type};}catch(e){out[k]={error:String(e)}}}return out})()""" \
        % json.dumps({"ziel": target, "kontrolle": CONTROL})
    res = c.eval(js)
    print(json.dumps(res, indent=1, ensure_ascii=False))
    ok = False
    try:
        ok = res["ziel"]["size"] == marker and res["kontrolle"]["size"] != marker
    except Exception:
        pass
    print("marker.png =", marker, "Bytes | getestet:", EXT_DIR)
    print("ERGEBNIS:", "BESTANDEN" if ok else "FEHLGESCHLAGEN")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""capture_diff.py — Spiel neu laden, alle Sprite-Anfragen mitschneiden und die
noch unbekannten Sprites herunterladen.

Ergebnis:
  /tmp/capture_urls.json     alle Anfragen des Laufs
  candidates_diff/*.png      Sprites, die (noch) nicht in collectibles.txt stehen

Aufruf: python3 capture_diff.py [port] [sekunden]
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
SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 75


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
    c.call("Network.enable", {"maxTotalBufferSize": 200_000_000})
    c.call("Page.enable", {})
    c.call("Page.reload", {"ignoreCache": True})
    urls = {}
    t0 = time.time()
    while time.time() - t0 < SECS:
        try:
            m = json.loads(c.ws.recv())
        except Exception:
            break
        if m.get("method") == "Network.requestWillBeSent":
            p = m["params"]
            urls[p["requestId"]] = p["request"]["url"]
    allurls = list(urls.values())
    json.dump([{"url": u} for u in allurls], open("/tmp/capture_urls.json", "w"), indent=1)
    sprites = sorted({m.group(1) for m in (re.search(r"building_lib/([0-9a-f]{40})\.png", u) for u in allurls) if m})
    k = known()
    diff = [h for h in sprites if h not in k]
    print("Anfragen: %d | Sprites: %d | bekannt: %d | unbekannt: %d"
          % (len(allurls), len(sprites), len(k), len(diff)))
    os.makedirs(OUTDIR, exist_ok=True)
    got = 0
    for h in diff:
        p = os.path.join(OUTDIR, h + ".png")
        if os.path.exists(p) and os.path.getsize(p) > 100:
            got += 1
            continue
        try:
            req = urllib.request.Request(
                "https://www.diesiedleronline.de/frontend/GFX_HASHED/building_lib/%s.png" % h,
                headers={"User-Agent": "curl/8"})
            open(p, "wb").write(urllib.request.urlopen(req, timeout=15).read())
            got += 1
        except Exception:
            pass
    print("unbekannte Sprites geladen:", got, "->", OUTDIR)


if __name__ == "__main__":
    main()

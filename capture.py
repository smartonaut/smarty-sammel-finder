#!/usr/bin/env python3
"""capture.py — Netzwerk-Mitschnitt eines CDP-Browsers (URLs + Statuscode).

Zweck: herausfinden, welche Dateien der Siedler-Client laedt — insbesondere den
Index, der Sprite-Dateinamen auf die gehashten PNGs abbildet.

Aufruf: python3 capture.py [port] [sekunden] [--reload]
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import cdp  # noqa: E402

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 9233
SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 60
RELOAD = "--reload" in sys.argv


def main():
    c, page = cdp.connect(PORT)
    c.call("Network.enable", {"maxTotalBufferSize": 200_000_000, "maxResourceBufferSize": 20_000_000})
    c.call("Page.enable", {})
    if RELOAD:
        c.call("Page.reload", {"ignoreCache": True})
    urls, done = {}, {}
    t0 = time.time()
    while time.time() - t0 < SECS:
        try:
            m = json.loads(c.ws.recv())
        except Exception:
            break
        meth = m.get("method")
        if meth == "Network.requestWillBeSent":
            p = m["params"]
            urls[p["requestId"]] = p["request"]["url"]
        elif meth == "Network.loadingFinished":
            pass
    out = [{"url": u} for u in urls.values()]
    json.dump(out, open("/tmp/capture_urls.json", "w"), indent=1)
    pngs = [u for u in urls.values() if ".png" in u]
    others = [u for u in urls.values() if ".png" not in u]
    print("Requests:", len(urls), "| PNG:", len(pngs), "| andere:", len(others))
    for u in others[:60]:
        print("  ", u[:150])
    print("Liste: /tmp/capture_urls.json")


if __name__ == "__main__":
    main()

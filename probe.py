#!/usr/bin/env python3
"""probe.py — Diagnose: welche Sprite-URLs liefert der Browser aus, mit/ohne Extension?"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.expanduser("~/.hermes/cache/scratch/siedler"))
import cdp2  # noqa: E402

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 9288
URLS = {
    "sammel_3d22": "3d22e289f157476f3a79a53c1ce2d16b29064c8a",
    "sammel_6d11": "6d11dcde93afce91bc146f88e622f450201e4fff",
    "kontrolle_4708": "470899b868390b6017bb1ec6931cb2d7d83e35b2",
    "nichtvorhanden": "0000000000000000000000000000000000000000",
}
cdp2.PORT = PORT
c, page = cdp2.connect()
c.call("Page.enable", {})
print("page:", page.get("url"))
if "diesiedleronline" not in page.get("url", ""):
    c.call("Page.navigate", {"url": "https://www.diesiedleronline.de/de/spielen"})
    time.sleep(8)
js = """(async function(){var out={};for (const [k,h] of Object.entries(%s)){
  try{var r=await fetch('https://www.diesiedleronline.de/frontend/GFX_HASHED/building_lib/'+h+'.png',{cache:'no-store'});
  var b=await r.blob();out[k]={status:r.status,size:b.size};}catch(e){out[k]={error:String(e)}}}return out})()""" % json.dumps(URLS)
print(json.dumps(c.eval(js), indent=1))

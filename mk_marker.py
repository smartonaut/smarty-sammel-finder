#!/usr/bin/env python3
"""mk_marker.py — zeichnet den Ersatz-Marker (Wimpel/Fahne) fuer die Extension.

Warum Wimpel: der alte pinke Stern verschwindet auf Schnee (= helle Kacheln).
Der Wimpel hat eine schwarze Kontur (traegt gegen Weiss UND gegen dunkles Gelaende),
rote Flaeche mit weisser Schraege (Signalwirkung) und einen dunklen Mast.

Aufruf:  python3 mk_marker.py            -> schreibt ext/marker.png (56x56)
         python3 mk_marker.py --preview  -> zusaetzlich preview_marker.png (3 Untergruende)
"""
import sys
from PIL import Image, ImageDraw

OUT = "ext/marker.png"
PREVIEW = "preview_marker.png"
SIZE = 56
SS = 12  # Supersampling


def draw_marker(size=SIZE, ss=SS):
    S = size * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def px(v):
        return int(round(v * S / 56.0))

    BLACK = (12, 12, 12, 255)
    POLE = (38, 38, 44, 255)
    POLE_HI = (128, 128, 140, 255)
    RED = (28, 96, 240, 255)      # blau: auf Schnee und auf Wiese klar zu sehen
    WHITE = (255, 255, 255, 255)  # weisser Streifen, liegt zwischen zwei blauen Feldern
    SHADOW = (0, 0, 0, 140)
    GOLD = (255, 208, 40, 255)

    # --- Schatten am Mastfuss (verankert den Marker auf jedem Untergrund)
    d.ellipse([px(8), px(47), px(34), px(54)], fill=SHADOW)

    # --- Mast (etwas dicker, damit er im Spiel nicht wegskaliert)
    d.rectangle([px(17), px(3), px(23), px(48)], fill=POLE, outline=BLACK, width=px(1.1))
    d.line([px(18.6), px(4), px(18.6), px(47)], fill=POLE_HI, width=px(0.9))

    # --- Wimpel (grosses Dreieck, zeigt nach rechts)
    tip = (px(54), px(19))
    top = (px(23), px(4))
    bot = (px(23), px(36))
    d.polygon([top, tip, bot], fill=RED, outline=BLACK, width=px(1.6))

    # weisse Schraege im Wimpel (zwei Baender, am Dreieck beschnitten)
    flag = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flag)
    fd.polygon([top, tip, bot], fill=RED)
    # Baender: geneigte Streifen
    fd.line([px(4), px(24), px(38), px(4)], fill=WHITE, width=px(3.6))
    # auf das Dreieck zurueckschneiden
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).polygon([top, tip, bot], fill=255)
    im.paste(flag, (0, 0), mask)

    # Sticker-Rand: blau -> weisser Ring -> schwarze Kontur. Der weisse Ring
    # haelt den Wimpel auch vor dunklem Gelaende (Nacht/Stein) auseinander.
    cx = (top[0] + tip[0] + bot[0]) / 3.0
    cy = (top[1] + tip[1] + bot[1]) / 3.0

    def shrink(pt, f):
        return (cx + (pt[0] - cx) * f, cy + (pt[1] - cy) * f)

    inner = [shrink(pt, 0.88) for pt in (top, tip, bot)]
    d.line(inner + [inner[0]], fill=(250, 250, 250, 255), width=px(1.6), joint="curve")
    d.line([top, tip, bot, top], fill=BLACK, width=px(2.0), joint="curve")

    # goldene Spitze am Mast
    d.ellipse([px(17.2), px(0.2), px(22.8), px(5.8)], fill=GOLD, outline=BLACK, width=px(1.0))

    return im.resize((size, size), Image.LANCZOS)


def write_icons(m):
    """48er und 128er Icon fuer die Erweiterung (gleiche Zeichnung, transparent)."""
    for size in (48, 128):
        ico = draw_marker(size=size, ss=8 if size > 60 else 6)
        p = "ext/icon-%d.png" % size
        ico.save(p)
        print("geschrieben:", p, ico.size)


def main():
    m = draw_marker()
    m.save(OUT)
    print("geschrieben:", OUT, m.size)
    write_icons(m)

    if "--preview" in sys.argv:
        # drei Untergruende: Schnee (fast weiss), Wiese (mittelgruen), Nacht (dunkel)
        bgs = [(246, 248, 252), (96, 132, 72), (26, 30, 46)]
        cell = SIZE * 3
        pad = 18
        W = cell * 3 + pad * 4
        H = cell + pad * 2
        sheet = Image.new("RGB", (W, H), (232, 232, 232))
        for i, bg in enumerate(bgs):
            x0 = pad + i * (cell + pad)
            cellim = Image.new("RGB", (cell, cell), bg)
            # ein paar "Schneeschollen" als Stoerung
            if i == 0:
                dr = ImageDraw.Draw(cellim)
                for cx, cy, r in ((28, 40, 10), (44, 120, 14), (120, 70, 9), (150, 130, 12)):
                    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(228, 234, 244))
            big = m.resize((cell, cell), Image.NEAREST)
            cellim.paste(big, (0, 0), big)
            sheet.paste(cellim, (x0, pad))
        sheet.save(PREVIEW)
        print("geschrieben:", PREVIEW, sheet.size)


if __name__ == "__main__":
    main()

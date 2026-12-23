---
title: Welche Sammelobjekte werden markiert?
description: Liste der Sammelobjekt-Typen in Die Siedler Online, die der Sammel-Finder sichtbar macht – Kräuter, Fässer, Vogelscheuchen, Banner, Zuckerstangen und mehr.
---

# Welche Sammelobjekte werden markiert?

Die Erweiterung kennt eine Liste von Sprite-Kennungen (SHA1) — jede steht für ein
Bild, das der Client für ein Sammelobjekt lädt. Das Spiel selbst benennt diese
Typen in seiner Konfiguration, unter anderem:

| Typ | im Spiel sichtbar als |
|---|---|
| `CollectibleHerbs` | Kräuter |
| `CollectibleWineBarrel` | Weinfass / Fass |
| `CollectibleScarecrow` | Vogelscheuche |
| `CollectibleBanner` | Banner / Fahne |
| `CollectibleChristmasCandy` | Zuckerstange |
| `CollectibleChristmasBells` | Glocke |
| `CollectibleChristmasGingerbread` | Lebkuchenmann |
| `CollectibleFurs`, `CollectibleFurs2` | Felle / Leder |
| `CollectiblePumpkin` | Kürbis |
| `CollectibleGrainSacks` | Getreidesäcke |
| `CollectibleWickerBasket` | Weidenkorb |
| `CollectibleBronzeCauldron` | Bronzekessel |
| `CollectibleFoodCart` | Essenswagen |
| `CollectibleEggpaint`, `CollectiblePlainEgg` | Ostereier / Farben |
| `CollectibleMagicStone`, `CollectibleSacredStone`, `CollectibleObsidianShard`, `CollectibleAdamantium` | Steine und Erze |
| `CollectibleBlueCrystal` | blauer Kristall |
| `CollectibleCakeDough`, `CollectibleCandles`, `CollectibleKettle`, `CollectibleRobustTools` | Backteig, Kerzen, Kessel, Werkzeug |

Je Typ gibt es mehrere Bildvarianten (Events, Jahreszeiten, Sprachversionen) —
deshalb sind in der Liste deutlich mehr Einträge als Typen.

## Vollständigkeit

Die Liste wächst mit jeder Gegenprobe. Aktuell sind es **56 Kennungen**. Fehlt
etwas auf deiner Karte, hilft ein [Issue](https://github.com/smartonaut/siedler-sammel-finder/issues)
mit der Angabe, welches Objekt gemeint ist — neue Objekte kommen meist mit
Event-Updates ins Spiel.

## Wie man ein fehlendes Objekt erkennt

Ein nicht gelistetes Objekt bleibt einfach unverändert — es sieht aus wie immer.
Ein **falsch** gelistetes Objekt würde dagegen ein Gebäudeteil in einen Wimpel
verwandeln; solche Kandidaten werden vor der Aufnahme im Spiel gegengeprüft.

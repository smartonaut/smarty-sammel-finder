---
title: Veröffentlichung in den Browser-Stores
description: Was für Chrome Web Store, Microsoft Edge Add-ons, Opera Add-ons und addons.mozilla.org nötig ist — Stand und offene Schritte für den Siedler Sammel-Finder.
---

# Veröffentlichung in den Stores

Die Pakete entstehen mit `python3 build.py`:

| Paket | Ziel-Store |
|---|---|
| `dist/siedler-sammel-finder-<v>-chromium.zip` | Chrome Web Store, Microsoft Edge Add-ons, Opera Add-ons |
| `dist/siedler-sammel-finder-<v>-firefox.zip` | addons.mozilla.org (AMO) |

Opera und Edge nehmen dasselbe ZIP wie Chrome — es ist dieselbe
Manifest-V3-Fassung. Opera GX (der Gaming-Browser) nutzt dieselbe Technik.

## Was jeder Store braucht

* Ein Entwicklerkonto (Chrome: einmalig Gebühr, Edge/Opera/AMO: kostenlos).
* Die ZIP-Datei mit `manifest.json` im Wurzelverzeichnis.
* Eine Beschreibung (kurz und lang) und mindestens ein Screenshot.
* Eine Datenschutzerklärung als URL — vorhanden:
  <https://smartonaut.github.io/siedler-sammel-finder/datenschutz.html>
* Angabe der Berechtigungen und ihrer Begründung (siehe unten).
* Bei Opera zusätzlich eine Kategorie („Games" bzw. „Productivity") und Tags.

## Begründung der Berechtigungen (für die Store-Formulare)

| Berechtigung | Begründungstext |
|---|---|
| `declarativeNetRequest` | Biegt ausschließlich Bild-Anfragen bestimmter Spiel-Assets auf ein eigenes Markerbild um. Kein Zugriff auf Seiteninhalte, keine Ausführung von Fremdcode. |
| `storage` | Merkt sich den Ein-/Aus-Schalter des Markers. |
| Host `https://www.diesiedleronline.de/*` | Die Regeln sollen nur im Spiel greifen. |

## Stand

* Chromium-Paket: in Brave (Chromium 158) und **Opera 143 (Chromium 160)** per
  Ende-zu-Ende-Test belegt.
* Firefox-Paket: `web-ext lint` ohne Fehler, temporär installierbar.
* Store-Einreichung: noch nicht erfolgt — dafür sind Konten und eine manuelle
  Freigabe nötig.

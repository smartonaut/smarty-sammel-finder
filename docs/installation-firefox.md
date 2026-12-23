---
title: Installation in Firefox
description: Anleitung für Firefox – temporär über about:debugging oder dauerhaft über eine signierte Fassung (AMO / Developer Edition).
---

# Installation: Firefox

Firefox verlangt für dauerhaft installierte Erweiterungen eine Signatur. Für den
Einstieg genügt die temporäre Installation — sie gilt bis zum Neustart des
Browsers.

## Temporär (einfachster Weg)

1. Paket `siedler-sammel-finder-<version>-firefox.zip` aus den
   [Releases](https://github.com/smartonaut/siedler-sammel-finder/releases)
   entpacken.
2. `about:debugging#/runtime/this-firefox` öffnen.
3. **Temporäre Erweiterung laden …** anklicken.
4. Im entpackten Ordner die Datei `manifest.json` auswählen.
5. Das Spiel neu laden.

Nach einem Firefox-Neustart ist die Erweiterung wieder weg und muss erneut geladen
werden.

## Dauerhaft

Zwei Wege:

* **Signierte Fassung** über addons.mozilla.org installieren, sobald sie dort
  veröffentlicht ist.
* **Firefox Developer Edition oder Nightly** verwenden und in
  `about:config` die Einstellung `xpinstall.signatures.required` auf `false`
  setzen; danach lässt sich das Paket dauerhaft installieren.

## Warum das bei Firefox anders ist

Firefox erlaubt aus Sicherheitsgründen keine unsignierten Erweiterungen in der
normalen Release-Version. Chromium-Browser fragen stattdessen nur einmalig nach
dem Entwicklermodus.

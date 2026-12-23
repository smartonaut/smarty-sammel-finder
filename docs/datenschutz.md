---
title: Datenschutz
description: Der Siedler Sammel-Finder sammelt keine Daten, sendet nichts an Server und braucht keine Konten.
---

# Datenschutz

Die Erweiterung sammelt **keine** Daten.

* Keine Analyse, kein Tracking, keine Telemetrie.
* Keine Verbindung zu Servern außer denen des Spiels selbst — die Erweiterung
  stellt von sich aus keine Netzwerk-Anfragen.
* Keine Konten, keine Anmeldung, keine Zahlungsdaten.
* Gespeichert wird ausschließlich eine lokale Einstellung („Marker an/aus") über
  `chrome.storage.local` bzw. `browser.storage.local`.

## Was die Erweiterung technisch darf

| Berechtigung | Zweck |
|---|---|
| `declarativeNetRequest` | Bild-Anfragen bestimmter Spiel-Sprites auf ein Markerbild umbiegen |
| `storage` | Schalter an/aus merken |
| `host_permissions` auf `diesiedleronline.de` | damit die Regeln nur im Spiel greifen |

---
title: Problembehandlung – es passiert nichts
description: Der Marker erscheint nicht? Diese Checkliste hilft bei Chrome, Edge, Brave, Opera und Firefox weiter.
---

# Es passiert nichts — Checkliste

1. **Steht die Erweiterung auf „an"?**
   Symbol in der Symbolleiste anklicken; im Popup muss „Marker anzeigen" aktiv sein.
2. **Ist die Erweiterung aktiv?**
   In `chrome://extensions` bzw. `about:debugging` nachsehen, ob sie aufgeführt und
   eingeschaltet ist. Bei Firefox nach einem Neustart erneut laden — die temporäre
   Installation gilt nur bis dahin.
3. **Spiel neu laden.**
   Bereits geladene Bilder bleiben im Cache. Seite neu laden (F5 bzw. Strg+R)
   oder das Spiel einmal schließen und neu starten.
4. **Richtige Sprachversion?**
   Die Liste gilt für `www.diesiedleronline.de`. Auf anderen Domains greift sie
   nicht.
5. **Nach einem Spiel-Update?**
   Dann sind mit hoher Wahrscheinlichkeit neue Bild-Kennungen im Umlauf und die
   Liste ist veraltet. Siehe [Liste pflegen](selbst-bauen.md).
6. **Konflikt mit anderen Erweiterungen?**
   Andere Skript- oder Werbeblocker können Anfragen umleiten. Testweise alle
   anderen Erweiterungen für die Spielseite deaktivieren.

Hilft nichts davon, bitte ein [Issue](https://github.com/smartonaut/siedler-sammel-finder/issues)
aufmachen mit: Browser und Version, Spielsprache, ob der Marker früher schon
einmal erschien, und — falls vorhanden — einem Screenshot.

# Smarty Sammel Finder

**Sammelobjekte in Die Siedler Online finden — mit einem Blick auf die Karte.**
Kurzform: *SmaSamFin*.
Kleine, kostenlose Browser-Erweiterung für Chrome, Edge, Brave, Opera und Firefox,
die Kräuter, Fässer, Vogelscheuchen, Banner, Zuckerstangen, Glocken,
Lebkuchenmänner und alle übrigen Sammelstücke durch einen blau-gelben Wimpel
markiert — auch auf Schnee und im dunklen Gelände gut zu sehen.

![Marker auf Schnee, Wiese und dunklem Untergrund](docs/img/marker-vorschau.png)

Die Erweiterung tauscht **ausschließlich im eigenen Browser** die Bild-Anfragen
bestimmter Spiel-Sprites gegen ein Markerbild (`declarativeNetRequest`). Es gehen
keine veränderten Anfragen an den Spielserver, es wird kein Spielcode verändert,
es wird nichts automatisch geklickt oder gesammelt.

**Anleitungen und Antworten** gibt es als ausführliche Dokumentation:
<https://smartonaut.github.io/smarty-sammel-finder/> · als Wiki auch direkt hier:
[Wiki](https://github.com/smartonaut/smarty-sammel-finder/wiki)

## Ausbau-Liste im Popup

Seit 1.0.4 zeigt das Popup unter dem Schalter eine zweite Liste: **„Ausbau nötig“** —
welche Gebäude noch unter Stufe 3 stehen (z. B. `Nadelholzforsthütte 6×S2, 2×S1 → 8 ausbauen`).
Die Zahlen kommen vom lokalen DSO-Dashboard im eigenen Netz (`http://192.168.1.238:8799/ausbau_data.json`);
die Erweiterung fragt **nichts** beim Spielserver ab und schickt nichts dorthin.
Dafür ist im Manifest der Host `http://192.168.1.238/*` eingetragen — ohne das Dashboard
im LAN bleibt der Abschnitt leer und meldet „Dashboard nicht erreichbar“.

## Installation

Fertige Pakete liegen unter [Releases](../../releases) bzw. entstehen mit
`python3 build.py` in `dist/`.

**Chrome, Edge, Brave, Opera, Vivaldi**

1. `dist/chromium/` (oder das Chromium-ZIP) entpacken.
2. `chrome://extensions` öffnen (Edge: `edge://extensions`, Opera: `opera://extensions`).
3. **Entwicklermodus** einschalten.
4. **Entpackte Erweiterung laden** → den entpackten Ordner auswählen.

**Firefox**

1. `dist/firefox/` (oder das Firefox-ZIP) entpacken.
2. `about:debugging#/runtime/this-firefox` öffnen.
3. **Temporäre Erweiterung laden** → `manifest.json` aus dem entpackten Ordner wählen.

Firefox lädt eine temporäre Erweiterung nur bis zum Neustart. Für dauerhaften
Betrieb braucht es eine Signatur (AMO) oder Firefox Developer Edition/Nightly mit
`xpinstall.signatures.required = false`.

Danach das Spiel normal starten — fertig. Über das Symbol in der Symbolleiste
lässt sich der Marker jederzeit an- und ausschalten.

## Wie die Liste entsteht

`collectibles.txt` enthält einen SHA1 pro Zeile: die Sprites, die als
Sammelobjekt erkannt sind. Der Client lädt Sprites content-addressed
(`/frontend/GFX_HASHED/building_lib/<sha1>.png`), deshalb ist die Liste der
einzige Wissensstand, den die Erweiterung braucht.

Nach einem Spiel-Update ändern sich diese Hashes. Vorgehen:

1. Spiel laden und die Anfragen mitschneiden (`capture_diff.py`).
2. Sprites, die noch nicht in `collectibles.txt` stehen, werden heruntergeladen.
3. Kandidaten im Spiel gegenprüfen — ein falsch umgebogenes Sprite verfälscht
   Gebäude und fällt sofort auf.
4. Bestätigte Hashes in `collectibles.txt` eintragen, `python3 build.py` bauen,
   Version anheben, veröffentlichen.

`probe.py` hilft beim Prüfen im laufenden Spiel: es setzt Regeln zur Laufzeit um,
ohne die Erweiterung neu zu laden.

## Selbst bauen

```bash
python3 mk_marker.py --preview   # Marker + Icons zeichnen (braucht Pillow)
python3 build.py                 # ext/ + dist/{chromium,firefox} + ZIPs
python3 test_ext.py 9289         # Ende-zu-Ende-Test gegen einen Browser auf Port 9289
```

Für den Test wird ein beliebiger Chromium-Browser mit zwei Schaltern gestartet:

```bash
brave-browser --headless=new --user-data-dir=/tmp/pinky-test \
  --remote-debugging-port=9289 --load-extension=$PWD/dist/chromium about:blank
```

Der Test prüft echt: ein Sammel-Hash muss das Markerbild liefern (gleiche
Bytezahl wie `marker.png`), ein bekannter Nicht-Sammel-Hash muss unverändert
durchgehen.

Firefox-Manifest prüfen:

```bash
npx web-ext lint --source-dir dist/firefox
```

## Grenzen

* Nur die deutsche Spielversion (`diesiedleronline.de`). Andere Sprachversionen
  laden ihre Sprites von anderen Hosts mit eigenen Hashes.
* Kein Anspruch auf Vollständigkeit: die Liste wächst mit jeder Gegenprobe.
* Kein Safari-Paket.

## Getestet mit

| Browser | Ergebnis |
|---|---|
| Brave (Chromium 158) | Ende-zu-Ende-Test bestanden |
| Opera 143 (Chromium 160) | Ende-zu-Ende-Test bestanden |
| Firefox 161 | temporär installiert, `web-ext lint` ohne Fehler |

Chrome, Edge und Vivaldi nutzen dieselbe Fassung wie Brave und Opera. Wie man in
den Stores veröffentlicht: [docs/veroeffentlichung.md](docs/veroeffentlichung.md).

## Dokumentation

| Thema | Seite |
|---|---|
| Installation in Chrome, Edge, Brave, Opera, Vivaldi | [docs/installation-chromium.md](docs/installation-chromium.md) |
| Installation in Firefox | [docs/installation-firefox.md](docs/installation-firefox.md) |
| Welche Sammelobjekte markiert werden | [docs/sammelobjekte.md](docs/sammelobjekte.md) |
| Häufige Fragen | [docs/faq.md](docs/faq.md) |
| Es passiert nichts — Checkliste | [docs/problembehandlung.md](docs/problembehandlung.md) |
| Datenschutz | [docs/datenschutz.md](docs/datenschutz.md) |
| Selbst bauen und Liste pflegen | [docs/selbst-bauen.md](docs/selbst-bauen.md) |
| Versionsverlauf | [docs/changelog.md](docs/changelog.md) |
| Veröffentlichung in den Stores | [docs/veroeffentlichung.md](docs/veroeffentlichung.md) |

## Kurz gefragt

**Kostenlos?** Ja — kein Konto, keine Werbung, keine Anmeldung.
**Sammelt es automatisch?** Nein, es zeigt nur Marker; geklickt wird selbst.
**Sammelt es Daten?** Nein, siehe [Datenschutz](docs/datenschutz.md).
**Andere Sprachversionen?** Derzeit nur `diesiedleronline.de`.
**Nach einem Spiel-Update kein Marker?** Dann müssen neue Bild-Kennungen in die
Liste — siehe [Liste pflegen](docs/selbst-bauen.md).

## Rechtliches

Kein offizielles Werkzeug, keine Verbindung zu Ubisoft/CipSoft. Die Nutzung
geschieht auf eigenes Risiko; Modifikationen am Client können den
Nutzungsbedingungen des Spiels widersprechen. Das Repo enthält keine
Spieldateien — nur ein selbst gezeichnetes Markerbild und eine Liste von
Sprite-Kennungen.

## Danke

Danke an **Michał Sobkiewicz** (GitHub: [perceptron8](https://github.com/perceptron8)),
den Entwickler von **Pinky** — [github.com/perceptron8/pinky.ext](https://github.com/perceptron8/pinky.ext),
erhältlich für Chrome, Edge, Firefox und Opera.

Die Idee, die über Jahre gepflegte Sprite-Liste und die Selbstverständlichkeit,
mit der das alles kostenlos und ohne Konto funktioniert, kommen von ihm. Wenn dir
dieser Nachbau hilft, lohnt ein Blick auf das Original.

Stand des Originals: letzte Änderung im Repo am 22.10.2025 (Fassung 0.7.0). Neue
Sammelobjekte, die das Spiel seither ergänzt hat, können dort fehlen — deshalb
führt dieses Projekt seine eigene Liste und pflegt sie weiter.

Dieses Projekt ist ein Nachbau für Chromium-Browser mit eigenem Marker und eigener
Liste; von dort stammt kein Code und keine Datei, der Abgleich diente nur als
Gegenprobe. Wer die ursprüngliche Arbeit nutzt oder mag, sollte dort vorbeischauen
und sie unterstützen.

## Lizenz

MIT — siehe [LICENSE](LICENSE).

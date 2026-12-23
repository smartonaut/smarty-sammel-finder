// bg.js — Hintergrund der Erweiterung.
//
// Aufgabe im Betrieb: keine. Die Regeln liegen als statisches Regelset
// (rules.json) in der Erweiterung und greifen ohne Hintergrundprozess.
//
// Zusatz fuer die Entwicklung: applyMarkers(<hashes>) setzt die Regeln zur
// Laufzeit um, ohne dass die Erweiterung neu geladen werden muss. Damit lassen
// sich neue Sprite-Hashes im laufenden Spiel testen (siehe probe.py).
const ext = globalThis.browser ?? globalThis.chrome;

async function applyMarkers(hashes) {
  const marker = ext.runtime.getURL('marker.png');
  const old = await ext.declarativeNetRequest.getDynamicRules();
  await ext.declarativeNetRequest.updateDynamicRules({
    removeRuleIds: old.map(r => r.id),
    addRules: hashes.map((h, i) => ({
      id: 10000 + i,
      priority: 1,
      action: { type: 'redirect', redirect: { url: marker } },
      condition: {
        urlFilter: '/GFX_HASHED/building_lib/' + h + '.png',
        resourceTypes: ['xmlhttprequest', 'image', 'other'],
      },
    })),
  });
  const now = await ext.declarativeNetRequest.getDynamicRules();
  return now.length;
}

globalThis.applyMarkers = applyMarkers;

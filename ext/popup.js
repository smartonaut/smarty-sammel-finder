// popup.js — schaltet das statische Regelset an/aus und merkt sich den Zustand.
const ext = globalThis.browser ?? globalThis.chrome;
const RULESET = 'ruleset1';
const KEY = 'enabled';

async function ruleCount() {
  try {
    const res = await fetch(ext.runtime.getURL('rules.json'));
    const rules = await res.json();
    return Array.isArray(rules) ? rules.length : 0;
  } catch (e) {
    return 0;
  }
}

async function apply(enabled, el, state) {
  try {
    await ext.declarativeNetRequest.updateEnabledRulesets(
      enabled ? { enableRulesetIds: [RULESET] } : { disableRulesetIds: [RULESET] }
    );
    const n = await ruleCount();
    el.checked = enabled;
    state.textContent = enabled
      ? n + ' Sammelobjekte werden markiert.'
      : 'Marker aus — das Spiel zeigt alles unverändert.';
    await ext.storage.local.set({ [KEY]: enabled });
  } catch (e) {
    state.textContent = 'Konnte nicht umgeschaltet werden: ' + e.message;
  }
}

(async () => {
  const el = document.getElementById('on');
  const state = document.getElementById('state');
  const got = await ext.storage.local.get(KEY);
  const enabled = got[KEY] !== false; // Standard: an
  el.checked = enabled;
  const n = await ruleCount();
  state.textContent = enabled
    ? n + ' Sammelobjekte werden markiert.'
    : 'Marker aus — das Spiel zeigt alles unverändert.';
  el.addEventListener('change', () => apply(el.checked, el, state));
})();


// ---- Ausbau-Liste (Daten vom lokalen Dashboard, kein Kontakt zum Spielserver) ----
const AUSBAU_URL = 'http://192.168.1.238:8799/ausbau_data.json';

async function loadAusbau() {
  const list = document.getElementById('alist');
  const stand = document.getElementById('astand');
  if (!list) return;
  try {
    const r = await fetch(AUSBAU_URL + '?t=' + Date.now(), { cache: 'no-store' });
    const d = await r.json();
    const g = (d.groups || []);
    const todo = g.reduce((a, x) => a + x.todo, 0);
    stand.textContent = (d.ts || '').slice(5, 16);
    if (!g.length) {
      list.innerHTML = '<div class="ok">Alles auf mindestens Stufe ' + (d.ziel || 3) + ' \u2705</div>';
      return;
    }
    list.innerHTML = g.map(x => {
      const st = Object.entries(x.stufen).map(([s, n]) => n + '\u00d7S' + s).join(', ');
      return '<div class="row"><span class="nm">' + x.de + '</span>' +
             '<span class="st">' + st + ' \u2192 <span class="todo">' + x.todo + ' ausbauen</span></span></div>';
    }).join('') + '<div class="ok">insgesamt ' + todo + ' Gebäude unter Stufe ' + (d.ziel || 3) + '</div>';
  } catch (e) {
    stand.textContent = '';
    list.innerHTML = '<div class="ok">Dashboard nicht erreichbar (192.168.1.238:8799)</div>';
  }
}
loadAusbau();

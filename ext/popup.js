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

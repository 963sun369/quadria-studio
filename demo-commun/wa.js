/* Demande envoyée par WhatsApp : lien wa.me, sans API. Le visiteur appuie lui-même sur Envoyer. */
window.WA = (() => {
  const DEF = '33771419959', KEY = 'quadria-wa';
  const net = s => String(s || '').replace(/\D/g, '').replace(/^00/, '');
  const ok = n => /^[1-9]\d{7,14}$/.test(n);
  let saisi = net(new URLSearchParams(location.search).get('wa'));
  if (!ok(saisi)) try { saisi = net(localStorage.getItem(KEY)) } catch (e) { saisi = '' }
  const num = () => ok(saisi) ? saisi : DEF;
  const css = document.createElement('style');
  css.textContent = '.wa-b{display:grid;gap:8px;justify-items:start;margin-top:12px}.wa-b a{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 22px;border-radius:25px;background:#25d366;color:#06281a;font-weight:700;text-decoration:none}.wa-b small{font-size:14px;max-width:46ch}';
  document.head.append(css);
  function champ() {
    const s = document.querySelector('.demo .set'); if (!s) return;
    const l = document.createElement('label');
    l.innerHTML = 'WhatsApp qui reçoit<input id="wa-num" type="tel" inputmode="numeric" maxlength="20" autocomplete="off"><small id="wa-aide" style="font-weight:400"></small>';
    s.insertBefore(l, s.querySelector(':scope>button'));
    const i = l.querySelector('input'), a = l.querySelector('small'); i.value = num();
    const dit = () => a.textContent = ok(net(i.value)) ? 'Avec l’indicatif, sans le +.' : 'Commencez par l’indicatif, comme 336 ou 2126. En attendant, le numéro de Quadria reste utilisé.';
    i.oninput = () => { i.value = i.value.replace(/\D/g, ''); saisi = net(i.value); dit(); try { localStorage.setItem(KEY, saisi) } catch (e) { } document.querySelectorAll('.wa-b').forEach(b => b.remove()) }; dit();
  }
  // bloc : placé sous la confirmation, retiré dès que la confirmation change
  function put(el, nom, lignes) {
    el.parentNode.querySelectorAll('.wa-b').forEach(b => b.remove());
    const txt = ['Nouvelle demande, ' + nom, ...lignes.filter(Boolean), 'Envoyé depuis la démo Quadria Studio'].join('\n');
    const b = document.createElement('div'); b.className = 'wa-b';
    b.innerHTML = '<a target="_blank" rel="noopener">Envoyer sur WhatsApp</a><small>WhatsApp s’ouvre avec le message prêt. C’est vous qui appuyez sur Envoyer.</small>';
    b.firstChild.href = 'https://wa.me/' + num() + '?text=' + encodeURIComponent(txt);
    el.after(b);
    setTimeout(() => { const t = el.textContent, m = new MutationObserver(() => { if (el.textContent !== t) { b.remove(); m.disconnect() } }); m.observe(el, { childList: true, characterData: true, subtree: true }) }, 0);
  }
  addEventListener('DOMContentLoaded', champ);
  return { num, put, ok };
})();

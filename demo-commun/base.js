/* Socle des démos : réglages client, lien personnalisé, demandes reçues, pied de page */
window.Q = (() => {
  const $ = i => document.getElementById(i);
  const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  let o, C, leads;
  const base = () => ({ nom: o.nom, ville: 'Nice', m: 'eur' });
  // les prix sont des exemples : le dirham est un ordre de grandeur, pas un taux de change
  const money = n => C.m === 'dh' ? (Math.round(n * 5 / 10) * 10).toLocaleString('fr-FR') + ' DH' : Math.round(n).toLocaleString('fr-FR') + ' €';
  const texts = () => {
    document.querySelectorAll('[data-nom]').forEach(e => e.textContent = C.nom || o.nom);
    document.querySelectorAll('[data-ville]').forEach(e => e.textContent = C.ville || 'votre ville');
  };
  const list = () => $('leads').innerHTML = leads.map(l => `<li class="${l[3] ? 'new' : ''}"><time>${l[0]}</time><b>${esc(l[1])}</b><span>${esc(l[2])}</span></li>`).join('');
  const lead = (who, what, sansWa) => {
    const d = new Date(), t = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
    leads = [[t, who, what, 1], ...leads.map(l => l.slice(0, 3))].slice(0, 6); list();
    const [n, tel] = who.split(/, (?=[^,]*$)/);
    if (sansWa) document.querySelectorAll('.wa-b').forEach(b => b.remove()); else WA.put($('fait'), C.nom || o.nom, ['Nom : ' + n, 'Téléphone : ' + tel, 'Demande : ' + what]);
  };
  function init(opt) {
    o = opt; C = base(); leads = o.leads;
    try { C = { ...C, ...JSON.parse(localStorage.getItem(o.cle) || '{}') } } catch (e) { }
    const u = new URLSearchParams(location.search);
    for (const k of ['nom', 'ville', 'm']) if (u.get(k)) C[k] = u.get(k).slice(0, 32);
    if (C.m !== 'dh') C.m = 'eur';
    $('q-top').innerHTML = `<details class="demo"><summary><span>Quadria Studio, démonstration<span class="lg"> avec ${o.fictif}</span></span><b>Adapter au client</b></summary>
<div class="set"><label>Nom affiché<input id="q-nom" maxlength="32" autocomplete="off"></label><label>Ville<input id="q-ville" maxlength="32" autocomplete="off"></label><label>Marché<select id="q-m"><option value="eur">France, en euros</option><option value="dh">Maroc, en dirhams</option></select></label><button class="go" id="q-lien">Copier le lien à son nom</button></div><p id="q-msg" role="status"></p></details>`;
    $('recu').innerHTML = `<div class="in"><h2>${o.recuTitre}</h2><p class="lead">${o.recu}</p><ul id="leads" aria-live="polite"></ul><small>Demandes d’exemple. Rien ne part tout seul : le message WhatsApp ne s’envoie que si vous appuyez sur Envoyer.</small></div>`;
    $('pied').innerHTML = `<div class="in"><h2>Le même site, à votre nom</h2><p class="lead"><span data-nom></span>, <span data-ville></span>, est ${o.fictif}. Prix d’exemple. Une réalisation Quadria Studio, <a href="https://quadria.studio">quadria.studio</a></p></div>`;
    const fill = () => { $('q-nom').value = C.nom; $('q-ville').value = C.ville; $('q-m').value = C.m };
    const keep = () => { texts(); try { localStorage.setItem(o.cle, JSON.stringify(C)) } catch (e) { } };
    $('q-nom').oninput = e => { C.nom = e.target.value; keep() };
    $('q-ville').oninput = e => { C.ville = e.target.value; keep() };
    $('q-m').onchange = e => { C.m = e.target.value; if (['Nice', 'Casablanca'].includes(C.ville)) C.ville = C.m === 'dh' ? 'Casablanca' : 'Nice'; fill(); keep(); o.maj() };
    $('q-lien').onclick = async () => {
      const l = location.origin + location.pathname + '?' + new URLSearchParams({ nom: C.nom || o.nom, ville: C.ville, m: C.m, wa: WA.num() });
      try { await navigator.clipboard.writeText(l); $('q-msg').textContent = 'Lien copié. La personne qui l’ouvre voit ce nom, cette ville et cette monnaie, et ses demandes vont vers ce numéro WhatsApp.' }
      catch (e) { $('q-msg').textContent = 'Copiez ce lien : ' + l }
    };
    fill(); texts(); list();
  }
  return { init, money, lead, esc, dh: () => C.m === 'dh', calm: matchMedia('(prefers-reduced-motion:reduce)').matches };
})();

/* Donne aux démos la forme d'un vrai site : accueil, menu, une page à la fois.
   Le cube Quadria guide la personne vers ce qu'elle n'a pas encore vu. */
window.SITE = o => {
  const $ = (s, r = document) => r.querySelector(s), nom = `<span ${o.nom || 'data-nom'}></span>`;
  const css = document.documentElement.style;
  for (const [k, v] of Object.entries({ '--s-vif': o.vif, '--s-survif': o.survif, '--s-fond': o.fond, '--s-encre': o.encre, '--s-r': o.rayon })) if (v) css.setProperty(k, v);
  const E = {}; // page -> éléments
  for (const [k, p] of Object.entries(o.pages)) E[k] = p[1].flatMap(s => [...document.querySelectorAll(s)]);
  const cacher = (o.cacher || []).flatMap(s => [...document.querySelectorAll(s)]); cacher.forEach(e => e.classList.add('s-nav-vieux'));
  const pub = Object.keys(o.pages).filter(k => o.pages[k][2] !== 'pro'), men = pub.filter(k => !o.pages[k][2]), pro = Object.keys(o.pages).filter(k => o.pages[k][2] === 'pro');
  const tete = document.createElement('div'); tete.className = 's-tete'; tete.setAttribute('role', 'navigation'); tete.setAttribute('aria-label', 'Menu du site');
  tete.innerHTML = `<strong>${nom}</strong><button type="button" class="s-menu" aria-expanded="false">Menu</button><div class="s-l"><button type="button" data-va="accueil">Accueil</button>${men.filter(k => k !== o.go[1]).map(k => `<button type="button" data-va="${k}">${o.pages[k][0]}</button>`).join('')}<button type="button" class="s-go" data-va="${o.go[1]}">${o.go[0]}</button></div>`;
  const ac = document.createElement('section'); ac.className = 'ac'; const a = o.accueil;
  const garde = (a.garde || []).flatMap(s => [...document.querySelectorAll(s)]), aussi = (a.aussi || []).flatMap(s => [...document.querySelectorAll(s)]);
  ac.innerHTML = `${garde.length ? '' : `<div class="ac-h" style="--p:url('${a.photo}');--pos:${a.pos || '50% 50%'}"><div><h1>${a.titre.replace(/ (?=[?:!;])/g, '\u00a0')}</h1><p>${a.texte}</p><div class="ac-b">${a.boutons.map((b, i) => `<button type="button" class="s-go${i ? ' b' : ''}" data-va="${b[1]}">${b[0]}</button>`).join('')}</div></div></div>`}
<dl class="ac-i">${a.infos.map(i => `<div><dt>${i[0]}</dt><dd>${i[1]}</dd></div>`).join('')}</dl>${a.plus || ''}
<div class="ac-p"><h2>${a.sous}</h2><ul>${a.liste.map(l => `<li><button type="button" data-va="${l[2]}"><b>${l[0]}</b>${l[1]}</button></li>`).join('')}</ul></div>
<p style="padding:0 max(5vw,16px) 34px;max-width:none"><small>Adresse, horaires et équipe d’exemple. ${a.credit || 'Photo d’illustration : Unsplash.'}</small></p>`;
  E.accueil = [...garde, ac, ...aussi];
  const repere = $(o.apres || '#q-top'); repere.after(tete, ...garde, ac, ...aussi);
  let vu = new Set, page = '';
  try { vu = new Set(JSON.parse(sessionStorage.getItem('s-vu' + location.pathname) || '[]')) } catch (e) { }
  function va(k, haut = true, hist = true) {
    if (!E[k]) return; const change = k !== page; page = k; vu.add(k); try { sessionStorage.setItem('s-vu' + location.pathname, JSON.stringify([...vu])) } catch (e) { }
    if (change) { for (const n in E) for (const e of E[n]) if (!E[k].includes(e)) e.style.setProperty('display', 'none', 'important'); for (const e of E[k]) e.style.removeProperty('display') }
    tete.querySelectorAll('[data-va]').forEach(b => b.dataset.va === k ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current'));
    tete.classList.remove('o'); $('.s-menu', tete).setAttribute('aria-expanded', false);
    if (hist && change) history.pushState({ k }, '', k === 'accueil' ? location.pathname + location.search : '#' + k);
    if (change) { dispatchEvent(new Event('resize')); requestAnimationFrame(() => dispatchEvent(new Event('resize'))); o.vue && o.vue(k) }
    if (haut) scrollTo({ top: 0, behavior: 'instant' }); guide()
  }
  const chez = el => { for (const k in E) if (E[k].some(e => e === el || e.contains(el))) return k };
  // un lien ou un défilement vers une page cachée l'ouvre d'abord
  const sv = Element.prototype.scrollIntoView;
  Element.prototype.scrollIntoView = function (x) { const k = chez(this); if (k && k !== page) va(k, false); return sv.call(this, x) };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-va]'); if (b) { e.preventDefault(); va(b.dataset.va); return }
    const l = e.target.closest('a[href^="#"]'); if (!l) return; const id = l.getAttribute('href').slice(1); if (!id) return;
    const c = document.getElementById(id), k = c ? chez(c) : E[id] && id; if (!k) return; e.preventDefault();
    if (k !== page) va(k); if (c && E[k][0] !== c) sv.call(c, { behavior: 'instant' }); else if (c) sv.call(c, { behavior: 'instant' })
  });
  $('.s-menu', tete).onclick = e => { const on = tete.classList.toggle('o'); e.currentTarget.setAttribute('aria-expanded', on) };
  addEventListener('popstate', e => { const k = (e.state && e.state.k) || 'accueil'; va(k, true, false) });
  /* le guide */
  const g = document.createElement('div'); g.id = 'guide-q'; const c = o.cube || ['#8fa0ff', '#2f44c8', '#0f1b3d'];
  const cube = `<svg viewBox="4 0 188 188" aria-hidden="true"><mask id="gm"><rect width="200" height="200" fill="#fff"/><path d="M157.55 88.2 192.88 108.6V149.4L157.55 169.8 122.22 149.4V108.6Z" fill="#000"/></mask><g mask="url(#gm)"><path d="M17.25 45 90 3 162.75 45 124.64 67 90 47 55.36 67Z" fill="${c[0]}"/><path d="M165.34 49.5V133.5L92.6 175.5V131.5L127.24 111.5V71.5Z" fill="${c[2]}"/><path d="M87.4 175.5 14.66 133.5V49.5L52.76 71.5V111.5L87.4 131.5Z" fill="${c[1]}"/></g><path d="M157.55 129 128.97 112.5 157.55 96 186.13 112.5Z" fill="#FFB27A"/><path d="M157.55 129 186.13 112.5V145.5L157.55 162Z" fill="#C94A06"/><path d="M157.55 129V162L128.97 145.5V112.5Z" fill="#FF6D1A"/></svg>`;
  g.innerHTML = `<div class="g-d g-l" hidden></div><div class="g-d g-m" role="status" hidden></div><button type="button" class="g-b" aria-label="Guide de la démonstration" aria-expanded="false">${cube}<span class="g-n"></span></button>`;
  document.body.append(g); const L = $('.g-l', g), M = $('.g-m', g), B = $('.g-b', g); let muet = false, t1;
  const reste = () => o.guide.filter(x => !vu.has(x[0]));
  function guide() {
    const r = reste(); $('.g-n', g).textContent = r.length || ''; $('.g-n', g).hidden = !r.length; L.hidden = true; M.hidden = true; B.setAttribute('aria-expanded', false); clearTimeout(t1);
    L.innerHTML = `<b>Le site, côté client</b>${pub.map(k => `<button type="button" class="p" data-va="${k}">${o.pages[k][0]}${vu.has(k) ? '' : '<i>à voir</i>'}</button>`).join('')}<b>Côté professionnel</b>${pro.map(k => `<button type="button" class="p" data-va="${k}">${o.pages[k][0]}${vu.has(k) ? '' : '<i>à voir</i>'}</button>`).join('')}<a href="/outils/?m=${o.metier}">Stock, planning, rappels</a><b>Quadria</b><a href="/${o.metier}/">L’offre pour votre métier</a>`;
    if (r.length && !muet) t1 = setTimeout(parle, 14000)
  }
  function parle() { const r = reste().find(x => x[0] !== page); if (!r || !L.hidden || document.hidden || $('dialog[open]')) return; M.innerHTML = `<button type="button" class="g-x" aria-label="Ne plus me guider">×</button><p>${r[1]}</p><button type="button" class="v" data-va="${r[0]}">Me montrer</button>`; M.hidden = false; g.classList.remove('s'); void g.offsetWidth; g.classList.add('s'); setTimeout(() => { M.hidden = true }, 11000) }
  B.onclick = () => { const on = L.hidden; L.hidden = !on; M.hidden = true; B.setAttribute('aria-expanded', on) };
  g.addEventListener('click', e => { if (e.target.closest('.g-x')) { muet = true; M.hidden = true; clearTimeout(t1) } });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { L.hidden = M.hidden = true } });
  // première page : celle du lien, sinon l'accueil. L'appel final se fait quand la démo est prête.
  const h = decodeURIComponent(location.hash.slice(1)), el = h && document.getElementById(h), dep = E[h] ? h : el && chez(el) || 'accueil';
  va(dep, true, false); window.SITE.va = va; addEventListener('load', () => dispatchEvent(new Event('resize')))
};

(d=>{const s=d.createElement('script');s.src='/commun/stats.js';d.head.append(s)})(document);

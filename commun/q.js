// Code partagé par l'accueil et les pages métier. window.TEXTES vient de textes.js.
const $=id=>document.getElementById(id);let LANG='fr';const LIDX={en:0,es:1,ar:2};
const norm=t=>t.replace(/[\u00a0\u202f]/g,' ').trim(),MAP={};for(const k in TEXTES)MAP[norm(k)]=TEXTES[k];
const tr=t=>{if(LANG==='fr')return null;const r=MAP[norm(t)];return r?r[LIDX[LANG]]:null};
const DYN={
 cmpHi:{fr:k=>`L'assistant coûte 49\u00a0€ par mois, soit ${k} fois moins que ce que vous perdez.`,en:k=>`The assistant costs €49 a month, ${k} times less than what you're losing.`,es:k=>`El asistente cuesta 49\u00a0€ al mes, ${k} veces menos de lo que pierde.`,ar:k=>`يكلّف المساعد 49 يورو شهريًا، أي أقل بـ${k} ${k>=3&&k<=10?'مرات':'مرة'} مما تخسره.`},
 cmpLo:{fr:()=>"Avec ces chiffres, l'assistant à 49\u00a0€ par mois ne serait pas vite rentable. Commencez par le bilan offert.",en:()=>'With these numbers, the assistant at €49 a month would not pay off quickly. Start with the free review.',es:()=>'Con estas cifras, el asistente a 49\u00a0€ al mes no sería rentable pronto. Empiece por el diagnóstico gratuito.',ar:()=>'بهذه الأرقام، لن يكون المساعد بـ49 يورو شهريًا مربحًا بسرعة. ابدأ بالتشخيص المجاني.'},
 yourLoss:{fr:v=>`D'après vos chiffres, environ ${v}\u00a0€ vous échappent chaque mois.`,en:v=>`Based on your numbers, about €${v} slips away every month.`,es:v=>`Según sus cifras, se le escapan unos ${v}\u00a0€ al mes.`,ar:v=>`حسب أرقامك، يفوتك حوالي ${v} يورو كل شهر.`}};
const D=(k,...a)=>DYN[k][LANG](...a),skipNode=el=>el.closest('script,style,svg,#wa-body,.langs,.wa-head,.notranslate');
function applyLang(l){LANG=l;const de=document.documentElement;de.lang=l;de.dir=l==='ar'?'rtl':'ltr';
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){if(skipNode(n.parentElement))continue;if(n.__fr===undefined)n.__fr=n.nodeValue;const src=n.__fr,t=src.trim();if(!t)continue;const x=tr(t);n.nodeValue=x?src.replace(t,x):src}
 document.querySelectorAll('[aria-label]').forEach(e=>{if(skipNode(e))return;if(e.__fr===undefined)e.__fr=e.getAttribute('aria-label');e.setAttribute('aria-label',tr(e.__fr)||e.__fr)});
 if(document.__fr===undefined)document.__fr=document.title;document.title=tr(document.__fr)||document.__fr;
 $('site-lang').value=l;try{localStorage.setItem('q_lang',l)}catch(e){}
 calc();if(window.surLangue)surLangue(l)}
// Page traduite par Google : elle vit sur translate.goog, le retour passe toujours par l'adresse d'origine
const TRAD=/\.translate\.goog$/.test(location.hostname),retour=l=>'https://quadria.studio'+location.pathname+'?lang='+l;
$('site-lang').addEventListener('change',e=>{const v=e.target.value;
 if(v.startsWith('g:')){location.href='https://quadria-studio.translate.goog'+location.pathname+'?_x_tr_sl=fr&_x_tr_tl='+v.slice(2)+'&_x_tr_hl='+(navigator.language||'fr').slice(0,2);return}
 if(TRAD){location.href=retour(v);return}applyLang(v)});
if(TRAD){$('site-lang').value='g:'+(new URLSearchParams(location.search).get('_x_tr_tl')||'');
 const b=document.createElement('div');b.className='retour-lang notranslate';b.translate=false;b.dir='ltr';
 for(const [l,t] of [['fr','Français'],['en','English'],['es','Español'],['ar','العربية']]){const a=document.createElement('a');a.textContent=t;a.lang=l;a.href=retour(l);a.onclick=e=>{e.preventDefault();location.href=retour(l)};b.append(a)}
 document.body.prepend(b)}
const nav=$('nav');addEventListener('scroll',()=>nav.classList.toggle('scrolled',scrollY>8),{passive:true});
// Calcul des pertes, ligne par ligne. Un mois = 52 semaines / 12.
const LOC={fr:'fr-FR',en:'en-GB',es:'es-ES',ar:'fr-FR'};
const fmt=(n,d=0)=>n.toLocaleString(LOC[LANG],{maximumFractionDigits:d,useGrouping:true}).replace(/\u202f/g,'\u00a0');
let touche=false;
function calc(){if(!$('c-msg'))return;const v=i=>Math.max(+$(i).min,Math.min(+$(i).max,+$(i).value||0)),r=(x,d)=>Math.round(x*10**d)/10**d,n=x=>r(x,x<20?1:0);
 const a=n(v('c-msg')*52/12),b=n(a*v('c-miss')/10),c=n(b*v('c-conv')/10),t=Math.round(c*v('c-cart')/10)*10;
 $('k1').textContent=fmt(a,1);$('k2').textContent=fmt(b,1);$('k3').textContent=fmt(c,1);$('k4').textContent='× '+fmt(v('c-cart'))+'\u00a0€';
 $('r-num').textContent=fmt(t)+'\u00a0€';$('r-cmp').textContent=t>=98?D('cmpHi',Math.floor(t/49)):D('cmpLo');
 if(touche&&$('r-loss'))$('r-loss').textContent=D('yourLoss',fmt(t))}
document.querySelectorAll('.stp').forEach(s=>{const i=s.querySelector('input');s.addEventListener('click',e=>{const p=+e.target.dataset.p;if(!p)return;const k=+i.step;let x=+i.value+p*k;x=p>0?Math.floor(x/k)*k:Math.ceil(x/k)*k;i.value=Math.max(+i.min,Math.min(+i.max,x));touche=true;calc()});
 i.addEventListener('input',()=>{touche=true;calc()});i.addEventListener('blur',()=>{i.value=Math.max(+i.min,Math.min(+i.max,+i.value||+i.min));calc()})});calc();
// Un lien vers un volet l'ouvre
const ouvre=h=>{if(h.length<2)return;const d=document.getElementById(decodeURIComponent(h.slice(1)));if(d&&d.tagName==='DETAILS'){d.open=true;requestAnimationFrame(()=>d.scrollIntoView())}};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a)ouvre(a.getAttribute('href'))});ouvre(location.hash);
document.querySelectorAll('[data-dialog]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();$(a.dataset.dialog).showModal()}));
// Numéro WhatsApp selon le pays (Maroc : +212, sinon +33)
fetch('https://ipapi.co/json/').then(r=>r.json()).then(d=>{if(d.country_code==='MA')document.querySelectorAll('.js-wa').forEach(a=>a.href='https://wa.me/212664028395')}).catch(()=>{});
addEventListener('DOMContentLoaded',()=>{if(TRAD)return;let l=new URLSearchParams(location.search).get('lang');if(!l){try{l=localStorage.getItem('q_lang')}catch(e){}}if(l&&LIDX[l]!==undefined)applyLang(l)});

// Hero conversation
const CONV={
  fr:{name:'Garage du Port',av:'G',msgs:[
    ['in','Bonsoir, vous faites vidange + plaquettes sur une Clio 4 ? C\'est combien ?','23:47'],
    ['out','Bonsoir ! Pour une Clio 4 : vidange avec filtre 89\u00a0€, plaquettes avant 120\u00a0€, pose comprise. Je vous propose demain 9 h ou 14 h ?','23:47'],
    ['in','14h svp','23:48'],
    ['out','C\'est noté pour demain 14 h ✅ Un acompte de 20\u00a0€ bloque le créneau :','23:48','Payer l\'acompte']]},
  da:{name:'Salon Yasmine',av:'Y',msgs:[
    ['in','Salam, 3andkom blassa ghedda l brushing ?','23:47'],
    ['out','Wa 3alaykom salam ! Ah, 3andna ghedda 10h wla 16h. Brushing 150 dh.','23:47'],
    ['in','16h 3afak','23:48'],
    ['out','Mzyan, tsjjlti ghedda m3a 16h ✅ Ghadi nsiftlek tdkira sbah.','23:48']]},
  en:{name:'Riviera Real Estate',av:'R',msgs:[
    ['in','Hi, is the 2-bedroom near the port still available? Could I visit on Saturday?','23:47'],
    ['out','Hi! Yes, it\'s available at €1,450 a month. On Saturday I can offer 10:30 or 15:00.','23:47'],
    ['in','10:30 works','23:48'],
    ['out','Booked for Saturday 10:30 ✅ You\'ll get the address and a reminder on Friday.','23:48']]},
  es:{name:'Clínica Veterinaria Sol',av:'S',msgs:[
    ['in','Hola, mi perro tiene que vacunarse. ¿Tienen cita esta semana?','23:47'],
    ['out','¡Hola! Sí: jueves a las 11:00 o viernes a las 17:30. La vacuna anual cuesta 65\u00a0€.','23:47'],
    ['in','El viernes, por favor','23:48'],
    ['out','Reservado el viernes a las 17:30 ✅ Le enviaremos un recordatorio el jueves.','23:48']]},
  ar:{name:'مطعم الياسمين',av:'ي',rtl:1,msgs:[
    ['in','مساء الخير، هل عندكم طاولة لأربعة أشخاص الليلة؟','23:47'],
    ['out','مساء النور! نعم، عندنا طاولة الساعة 20:30 أو 21:15.','23:47'],
    ['in','20:30 من فضلك','23:48'],
    ['out','تم الحجز الليلة الساعة 20:30 ✅ سنرسل لك تذكيرًا قبل ساعة.','23:48']]},
  it:{name:'Salone Bella',av:'B',msgs:[
    ['in','Ciao, avete posto domani per un taglio?','23:47'],
    ['out','Ciao! Sì, domani alle 10:00 o alle 16:30. Il taglio costa 35\u00a0€.','23:47'],
    ['in','Alle 16:30, grazie','23:48'],
    ['out','Prenotato per domani alle 16:30 ✅ Ti mandiamo un promemoria in mattinata.','23:48']]},
  de:{name:'Autowerkstatt Riviera',av:'A',msgs:[
    ['in','Hallo, was kostet ein Ölwechsel für einen Golf 7?','23:47'],
    ['out','Hallo! Ölwechsel mit Filter kostet 95\u00a0€. Passt Ihnen morgen um 9 oder um 14 Uhr?','23:47'],
    ['in','14 Uhr bitte','23:48'],
    ['out','Gebucht für morgen 14 Uhr ✅ Eine Anzahlung von 20\u00a0€ sichert den Termin:','23:48','Anzahlung bezahlen']]},
  pt:{name:'Imobiliária Atlântico',av:'A',msgs:[
    ['in','Olá, o T2 perto do porto ainda está disponível? Posso visitar no sábado?','23:47'],
    ['out','Olá! Sim, está disponível por 1450\u00a0€ por mês. No sábado tenho 10h30 ou 15h.','23:47'],
    ['in','10h30 está ótimo','23:48'],
    ['out','Visita marcada para sábado às 10h30 ✅ Enviamos a morada na sexta-feira.','23:48']]},
  tr:{name:'Kuaför Defne',av:'D',msgs:[
    ['in','Merhaba, yarın fön için yeriniz var mı?','23:47'],
    ['out','Merhaba! Evet, yarın 10:00 veya 16:00 uygun. Fön 25\u00a0€.','23:47'],
    ['in','16:00 lütfen','23:48'],
    ['out','Yarın 16:00 için randevunuz alındı ✅ Sabah size hatırlatma göndereceğiz.','23:48']]},
  ru:{name:'Ветклиника «Солнце»',av:'С',msgs:[
    ['in','Здравствуйте, можно записать собаку на прививку на этой неделе?','23:47'],
    ['out','Здравствуйте! Да: четверг в 11:00 или пятница в 17:30. Ежегодная прививка стоит 65\u00a0€.','23:47'],
    ['in','Пятница, пожалуйста','23:48'],
    ['out','Записали вас на пятницу, 17:30 ✅ Напомним в четверг.','23:48']]},
  zh:{name:'玫瑰花店',av:'玫',msgs:[
    ['in','你好，明天可以送一束玫瑰花吗？','23:47'],
    ['out','你好！可以，明天上午或下午送达。12枝玫瑰一束45欧元。','23:47'],
    ['in','下午，谢谢','23:48'],
    ['out','已为您预订明天下午送达 ✅ 请点击支付订金：','23:48','支付订金']]},
  nl:{name:'Kapsalon Noor',av:'N',msgs:[
    ['in','Hoi, hebben jullie morgen nog plek voor een knipbeurt?','23:47'],
    ['out','Hoi! Ja, morgen om 10:00 of 16:30. Knippen kost 35\u00a0€.','23:47'],
    ['in','16:30 graag','23:48'],
    ['out','Geboekt voor morgen 16:30 ✅ Je krijgt \'s ochtends een herinnering.','23:48']]},
};
const body=document.getElementById('wa-body');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let run=0;
function bubble(m,rtl){
  const d=document.createElement('div');d.className='msg '+m[0];if(rtl){d.dir='rtl';d.lang='ar'}
  d.textContent=m[1];
  if(m[3]){d.appendChild(document.createElement('br'));const p=document.createElement('span');p.className='pay';p.textContent=m[3];d.appendChild(p)}
  const t=document.createElement('time');t.textContent=m[2];d.appendChild(t);return d;
}
async function play(lang){
  const id=++run, c=CONV[lang];
  document.getElementById('wa-name').textContent=c.name;
  document.getElementById('wa-av').textContent=c.av;
  body.innerHTML='';
  const wait=ms=>new Promise(r=>setTimeout(r,reduce?0:ms));
  for(const m of c.msgs){
    if(id!==run)return;
    if(m[0]==='out'&&!reduce){const ty=document.createElement('div');ty.className='typing';ty.innerHTML='<i></i><i></i><i></i>';body.appendChild(ty);await wait(1100);if(id!==run)return;ty.remove()}
    body.appendChild(bubble(m,c.rtl));await wait(m[0]==='in'?900:1300);
  }
}
let autoCycle=false; // la conversation reste dans la langue choisie
document.querySelectorAll('.langs button').forEach(b=>b.addEventListener('click',()=>{autoCycle=false;
  document.querySelectorAll('.langs button').forEach(x=>x.setAttribute('aria-pressed',x===b));
  play(b.dataset.lang);
}));
play('fr');
(async()=>{const order=['fr','da','en','es','ar','it'];let k=0;while(true){await new Promise(r=>setTimeout(r,10500));if(!autoCycle)break;k=(k+1)%order.length;const l=order[k];document.querySelectorAll('.langs button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.lang===l));const btn=document.querySelector('.langs button[data-lang="'+l+'"]');if(btn){const bar=btn.parentElement,x=btn.getBoundingClientRect(),y=bar.getBoundingClientRect();bar.scrollBy({left:x.left<y.left?x.left-y.left:x.right>y.right?x.right-y.right:0,behavior:'smooth'})}play(l)}})();


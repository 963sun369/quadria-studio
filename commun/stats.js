// Mesure d'audience sans cookie (Umami). Inactive tant que l'identifiant est vide.
(ID=>{if(!ID||location.hostname!=='quadria.studio')return;const s=document.createElement('script');s.defer=true;s.src='https://cloud.umami.is/script.js';s.dataset.websiteId=ID;document.head.append(s)})('');

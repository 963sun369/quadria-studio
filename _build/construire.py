# Construit l'accueil, les 7 pages métier, les logos et textes.js.   python3 _build/construire.py
import json,re,os,sys
from html import escape
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
L=lambda p:open(R+p,encoding='utf-8').read()
def W(p,s):
    os.makedirs(os.path.dirname(R+p) or '.',exist_ok=True);open(R+p,'w',encoding='utf-8').write(s)
CAL='https://calendly.com/slaoui-aymar/audit-express-quadria-15-min';EXT='target="_blank" rel="noopener"'
T={}
def N(fr,en,es,ar):T[fr]=[en,es,ar];return fr
src=L('_build/avant.html')
def sec(a,b,s=src):
    i=s.index(a);return s[i:s.index(b,i)]
nbsp=lambda s:re.sub(r' (?=[€?!:;»])','&nbsp;',s)

# ---------- textes nouveaux ----------
ACC1=N("Vos clients écrivent, appellent, réservent. On vous donne le site, l'assistant et les outils de votre métier pour ne plus en perdre.","Your customers write, call and book. We give you the website, the assistant and the tools of your trade so you stop losing them.","Sus clientes escriben, llaman y reservan. Le damos la web, el asistente y las herramientas de su oficio para no perder ninguno más.","زبائنك يكتبون ويتصلون ويحجزون. نوفّر لك الموقع والمساعد وأدوات مهنتك حتى لا تخسر أحدًا منهم.")
N("Voir pour mon métier","See it for my trade","Ver para mi oficio","شاهد ما يناسب مهنتي")
N("Quel est votre métier ?","What is your trade?","¿Cuál es su oficio?","ما هي مهنتك؟")
N("Chaque métier a sa propre maison chez Quadria : ses outils, ses mots et ses démonstrations.","Every trade has its own house at Quadria: its tools, its words and its demos.","Cada oficio tiene su propia casa en Quadria: sus herramientas, sus palabras y sus demostraciones.","لكل مهنة بيتها الخاص في كوادريا: أدواتها ولغتها وعروضها التوضيحية.")
N("Choisir dans la liste","Choose from the list","Elegir en la lista","اختر من القائمة")
N("Votre maison s'affiche ici.","Your house appears here.","Su casa aparece aquí.","يظهر بيتك هنا.")
N("Entrer","Enter","Entrar","ادخل")
N("Voir un site d'exemple","See a sample website","Ver una web de ejemplo","شاهد موقعًا نموذجيًا")
N("Barbier","Barber","Barbero","حلاق رجالي")
VP=[N("Combien vous coûtent les messages sans réponse ?","How much do unanswered messages cost you?","¿Cuánto le cuestan los mensajes sin responder?","كم تكلّفك الرسائل التي تبقى دون رد؟"),N("Quatre questions, le calcul se fait sous vos yeux.","Four questions, and the maths happens before your eyes.","Cuatro preguntas y el cálculo se hace ante sus ojos.","أربعة أسئلة، والحساب يتم أمام عينيك.")]
VB=[N("Par où commencer ? Un bilan offert vous le dit","Where to start? A free review tells you","¿Por dónde empezar? Un diagnóstico gratuito se lo dice","من أين تبدأ؟ تشخيص مجاني يخبرك"),N("Votre fiche Google, vos avis, votre site et vos concurrents, regardés comme un client les voit.","Your Google listing, reviews, website and competitors, seen the way a customer sees them.","Su ficha de Google, sus reseñas, su web y sus competidores, vistos como los ve un cliente.","صفحتك على غوغل وتقييماتك وموقعك ومنافسوك، كما يراهم الزبون.")]
VC=[N("En place en 48 h, et vous n'y touchez plus","Up and running in 48 hours, then nothing to manage","Listo en 48 h, y usted no toca nada más","جاهز خلال 48 ساعة، ولا تتدخل بعد ذلك"),N("Trois étapes, dont une seule vous demande un quart d'heure.","Three steps, and only one takes a quarter of an hour of your time.","Tres pasos, y solo uno le pide un cuarto de hora.","ثلاث خطوات، واحدة منها فقط تأخذ ربع ساعة من وقتك.")]
VG=[N("Ce qu'on vous garantit, noir sur blanc","What we guarantee, in writing","Lo que le garantizamos, por escrito","ما نضمنه لك، مكتوبًا"),N("Sans engagement, vos données et votre numéro restent à vous.","No commitment, your data and your number stay yours.","Sin compromiso, sus datos y su número siguen siendo suyos.","بلا التزام، وبياناتك ورقمك يبقيان لك.")]
VF=[N("Vos questions, nos réponses","Your questions, our answers","Sus preguntas, nuestras respuestas","أسئلتكم وإجاباتنا"),N("Numéro, langues, arrêt, propriété du site.","Number, languages, cancelling, who owns the site.","Número, idiomas, baja, propiedad de la web.","الرقم واللغات والإيقاف وملكية الموقع.")]
N("messages par semaine","messages a week","mensajes por semana","رسالة في الأسبوع")
N("sur 10","out of 10","de 10","من 10")
N("messages par mois","messages a month","mensajes al mes","رسالة في الشهر")
N("attendent trop longtemps","wait too long","esperan demasiado","تنتظر طويلًا")
N("auraient réservé chez vous","would have booked with you","habrían reservado con usted","كانوا سيحجزون عندك")
N("ce que dépense chacun","what each one spends","lo que gasta cada uno","ما ينفقه كل واحد")
N("Moins","Less","Menos","أقل");N("Plus","More","Más","أكثر")
N("Un mois compte un peu plus de 4 semaines. Le total est arrondi à la dizaine. C'est une estimation, pas une promesse de résultat.","A month is a little over 4 weeks. The total is rounded to the nearest ten. It is an estimate, not a promise of results.","Un mes tiene algo más de 4 semanas. El total se redondea a la decena. Es una estimación, no una promesa de resultados.","الشهر أكثر بقليل من 4 أسابيع. المجموع مقرّب إلى أقرب عشرة. هذا تقدير وليس وعدًا بنتيجة.")
N("Le bilan offert","The free review","El diagnóstico gratuito","التشخيص المجاني");N("Offert","Free","Gratis","مجاني")
N("Votre score sur 100","Your score out of 100","Su puntuación sobre 100","درجتك من 100")
N("Vos 3 problèmes les plus urgents","Your 3 most urgent problems","Sus 3 problemas más urgentes","أكثر 3 مشاكل إلحاحًا لديك")
N("Refait tous les 3 mois si vous êtes client, pour voir l'évolution","Redone every 3 months for clients, to see the progress","Repetido cada 3 meses si es cliente, para ver la evolución","يُعاد كل 3 أشهر إذا كنت زبونًا لدينا، لمتابعة التطور")
N("Faire mon bilan","Start my review","Hacer mi diagnóstico","ابدأ التشخيص")
N("Le bilan approfondi","The in-depth review","El diagnóstico a fondo","التشخيص المعمّق")
N("5 concurrents de votre quartier comparés : offres, prix, avis","5 competitors in your area compared: offers, prices, reviews","5 competidores de su barrio comparados: ofertas, precios, reseñas","مقارنة 5 منافسين في حيّك: العروض والأسعار والتقييمات")
N("Ce que vos clients disent de vous, classé par thème","What your customers say about you, sorted by theme","Lo que sus clientes dicen de usted, por temas","ما يقوله زبائنك عنك، مرتّبًا حسب الموضوع")
N("Un plan d'action daté, expliqué de vive voix","A dated action plan, explained in person","Un plan de acción con fechas, explicado de viva voz","خطة عمل بمواعيد محددة، نشرحها لك مباشرة")
N("En parler 15 minutes","Talk for 15 minutes","Hablarlo 15 minutos","لنتحدث 15 دقيقة")
N("Besoin d'une vraie étude, avec entretiens et questionnaires ? Elle est menée par une chercheuse en marketing, sur devis.","Need a full study, with interviews and questionnaires? It is run by a marketing researcher, on quote.","¿Necesita un estudio completo, con entrevistas y cuestionarios? Lo dirige una investigadora en marketing, con presupuesto.","تحتاج إلى دراسة كاملة بمقابلات واستبيانات؟ تُنجزها باحثة في التسويق، حسب عرض سعر.")
N("Ce que vous payez chaque mois","What you pay each month","Lo que paga cada mes","ما تدفعه كل شهر")
N("Assistant et rapport","Assistant and report","Asistente e informe","المساعد والتقرير")
N("Publications, si vous prenez l'option","Posts, if you take the option","Publicaciones, si elige la opción","المنشورات، إذا اخترت الخيار")
N("Avec l'option","With the option","Con la opción","مع الخيار")
N("Ces publications sont gratuites à diffuser. La publicité payante n'est pas comprise : si vous en voulez, son budget va directement à Meta ou à Google.","These posts cost nothing to publish. Paid advertising is not included: if you want some, the budget goes straight to Meta or Google.","Publicarlas no cuesta nada. La publicidad de pago no está incluida: si la quiere, el presupuesto va directamente a Meta o a Google.","نشر هذه المنشورات مجاني. الإعلانات المدفوعة غير مشمولة: إذا أردتها، تذهب ميزانيتها مباشرة إلى ميتا أو غوغل.")
N("+ 79 €","+ €79","+ 79 €","+ 79 يورو");N("49 €","€49","49 €","49 يورو");N("128 €","€128","128 €","128 يورو");N("500 €","€500","500 €","500 يورو")
N("Vos outils","Your tools","Sus herramientas","أدواتك");N("Bilan","Review","Diagnóstico","التشخيص");N("Mon métier","My trade","Mi oficio","مهنتي")
N("Une journée plus légère, outil par outil","A lighter day, tool by tool","Un día más ligero, herramienta a herramienta","يوم أخف، أداة بعد أداة")
N("Tout n'est pas prêt, et on vous le dit : chaque outil porte son état.","Not everything is ready, and we say so: each tool shows its status.","No todo está listo, y se lo decimos: cada herramienta indica su estado.","ليس كل شيء جاهزًا، ونقول ذلك بوضوح: حالة كل أداة مكتوبة.")
N("Disponible","Available","Disponible","متاح");N("Démonstration à essayer","Demo to try","Demostración para probar","عرض توضيحي للتجربة");N("En préparation","In preparation","En preparación","قيد التحضير")
N("Ne plus perdre un message, même à 22 h","Never lose a message again, even at 10 pm","No perder ni un mensaje, ni a las 22 h","لا تفقد أي رسالة، حتى في العاشرة ليلًا")
N("L'assistant répond, donne vos prix et note la demande. Elle arrive sur votre WhatsApp, déjà expliquée. Le même lien se place sur Google, Instagram, votre site et vos SMS.","The assistant replies, gives your prices and takes down the request. It reaches your WhatsApp already explained. The same link goes on Google, Instagram, your website and your texts.","El asistente responde, da sus precios y anota la solicitud. Llega a su WhatsApp ya explicada. El mismo enlace va en Google, Instagram, su web y sus SMS.","يرد المساعد ويعطي أسعارك ويسجّل الطلب، فيصلك على واتساب مشروحًا. ونضع الرابط نفسه على غوغل وإنستغرام وموقعك ورسائلك القصيرة.")
N("Parler à un assistant","Talk to an assistant","Hablar con un asistente","تحدث إلى مساعد")
N("Savoir ce qu'il reste, sans compter","Know what is left, without counting","Saber lo que queda, sin contar","اعرف ما تبقّى دون عدّ")
N("Un produit utilisé, c'est un de moins. Sous le seuil, la commande au fournisseur est déjà écrite. À la livraison, le stock remonte. Vous pouvez aussi imprimer des étiquettes et les scanner avec le téléphone.","One product used, one less in stock. Below the threshold, the supplier order is already written. On delivery, stock goes back up. You can also print labels and scan them with your phone.","Un producto usado, uno menos. Por debajo del umbral, el pedido al proveedor ya está escrito. A la entrega, el stock sube. También puede imprimir etiquetas y escanearlas con el teléfono.","كل منتج يُستعمل يُخصم من المخزون. تحت الحد، يكون طلب المورّد مكتوبًا مسبقًا. وعند التسليم يرتفع المخزون. يمكنك أيضًا طباعة ملصقات ومسحها بالهاتف.")
N("Essayer les outils","Try the tools","Probar las herramientas","جرّب الأدوات")
N("Un rendez-vous rappelé la veille, et le jour même","A reminder the day before, and on the day","Una cita recordada la víspera y el mismo día","تذكير بالموعد في اليوم السابق وفي اليوم نفسه")
N("Aujourd'hui, le message est prêt et vous l'envoyez d'un geste depuis votre WhatsApp. L'envoi tout seul est en préparation.","Today, the message is ready and you send it with one tap from your WhatsApp. Automatic sending is in preparation.","Hoy el mensaje está listo y usted lo envía con un gesto desde su WhatsApp. El envío automático está en preparación.","اليوم تكون الرسالة جاهزة وترسلها بلمسة من واتساب. أما الإرسال التلقائي فهو قيد التحضير.")
N("Et ceux qui préfèrent appeler ?","And those who prefer to call?","¿Y los que prefieren llamar?","وماذا عمّن يفضّل الاتصال؟")
N("Un appel manqué recevra un message avec le lien de votre assistant, et les mails arriveront au même endroit que le reste. On y travaille : ce n'est pas vendu tant que ce n'est pas prêt.","A missed call will get a text with your assistant's link, and emails will land in the same place as everything else. We are working on it: it is not sold until it is ready.","Una llamada perdida recibirá un mensaje con el enlace de su asistente, y los correos llegarán al mismo sitio que lo demás. Estamos en ello: no se vende hasta que esté listo.","المكالمة الفائتة ستتلقى رسالة فيها رابط مساعدك، وستصل الرسائل الإلكترونية إلى المكان نفسه. نعمل على ذلك: لا نبيعه قبل أن يصبح جاهزًا.")
N("Vous avez déjà un site ? On y ajoute la visite","Already have a website? We add the tour to it","¿Ya tiene web? Le añadimos la visita","لديك موقع بالفعل؟ نضيف إليه الجولة")
N("Un onglet Visiter, relié à un bouton de votre menu. Vos biens s'y visitent en 3D, avec le soleil à la bonne heure. Il nous faut le plan, les photos et l'orientation de chaque bien.","A Visit tab, linked to a button in your menu. Your homes can be toured in 3D, with the sun at the right time of day. We need the floor plan, the photos and the orientation of each home.","Una pestaña Visitar, enlazada a un botón de su menú. Sus inmuebles se visitan en 3D, con el sol a su hora. Necesitamos el plano, las fotos y la orientación de cada inmueble.","تبويب للزيارة مرتبط بزر في قائمتك. تُزار عقاراتك بتقنية ثلاثية الأبعاد مع ضوء الشمس في ساعته الصحيحة. نحتاج إلى المخطط والصور واتجاه كل عقار.")
N("Voir la visite","See the tour","Ver la visita","شاهد الجولة")
N("Le stock et les rappels s'installent avec votre site. Leur prix est annoncé avant de commencer.","Stock and reminders are set up with your website. Their price is agreed before we start.","El stock y los recordatorios se instalan con su web. Su precio se anuncia antes de empezar.","يُركَّب المخزون والتذكيرات مع موقعك، ويُعلن السعر قبل البدء.")
N("Voir la démonstration","See the demo","Ver la demostración","شاهد العرض التوضيحي")
N("Toutes les maisons Quadria","All Quadria houses","Todas las casas Quadria","كل بيوت كوادريا")
N("La démo de 15 minutes sur votre cas, le bilan avec vos 3 problèmes prioritaires, et le calculateur de pertes. Tout le reste est payant, avec le prix annoncé avant de commencer.","The 15-minute demo on your case, the review with your 3 priority problems, and the loss calculator. Everything else is paid, with the price agreed before we start.","La demo de 15 minutos sobre su caso, el diagnóstico con sus 3 problemas prioritarios y la calculadora de pérdidas. Todo lo demás es de pago, con el precio anunciado antes de empezar.","العرض المجاني لمدة 15 دقيقة حول حالتك، والتشخيص مع أهم 3 مشاكل لديك، وحاسبة الخسائر. كل ما عدا ذلك مدفوع، بسعر معلن قبل البدء.")
HEB=N("GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.","GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States.","GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos.","GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, الولايات المتحدة.")
src=re.sub(r'Render Services, Inc\.,[^<]*',HEB,src)
src=re.sub(r"La démo de 15 minutes sur votre cas, le score de votre audit[^<]*",next(k for k in T if k.startswith("La démo de 15 minutes sur")),src)

# ---------- métiers ----------
def M(**k):return k
ME=[
M(s='immo',n='Immo',opt='Agence immobilière',p='p-immo',demo='demo-immobilier',bot='immo',c='#8E1F45',d='#5E0F2B',l='#D98CA6',sur='#fff',lien='#8E1F45',pap='#F8EFF2',pa2='#EFDCE3',enc='#2B0D18',vif='#FFB9CD',ph='1690776337418-f5816dc723a4',calc=(20,4,1,2000),st=None,
 rp=N("Le visiteur reçoit l'adresse la veille, et un mot deux heures avant la visite.","The visitor gets the address the day before, and a note two hours before the viewing.","El visitante recibe la dirección la víspera y un aviso dos horas antes de la visita.","يتلقى الزائر العنوان في اليوم السابق، وتذكيرًا قبل الزيارة بساعتين.")),
M(s='styling',n='Styling',opt='Salon de coiffure & beauté',p='p-salon',demo='demo-salon',bot='salon',c='#8A5F0C',d='#5C3E05',l='#E5C26B',sur='#fff',lien='#805709',pap='#FAF5EA',pa2='#F0E5CC',enc='#2B2008',vif='#FFD98A',ph='1600948836101-f9ffda59d250',calc=(40,3,3,60),
 st=N("Colorations, soins, vernis : la teinte qui manque se voit avant le rendez-vous, pas pendant.","Colours, treatments, polishes: you spot the missing shade before the appointment, not during it.","Tintes, tratamientos, esmaltes: el tono que falta se ve antes de la cita, no durante.","الصبغات والعلاجات والطلاء: تلاحظ اللون الناقص قبل الموعد لا أثناءه."),
 rp=N("La cliente reçoit un mot la veille, et un autre le matin même.","The client gets a note the day before, and another that morning.","La clienta recibe un aviso la víspera y otro esa misma mañana.","تتلقى الزبونة تذكيرًا في اليوم السابق وآخر في الصباح نفسه.")),
M(s='barbier',n='Barber',opt='Barbier',p='p-barb',demo='demo-barbier',bot=None,c='#6F3D16',d='#47250A',l='#D29A67',sur='#fff',lien='#7A4418',pap='#F7F1EB',pa2='#EADBCD',enc='#22140A',vif='#FFC48F',ph='1776850476481-2bccba2e35c7',calc=(40,4,4,28),
 st=N("Lames, mousse, cires, serviettes : le tiroir ne se vide plus un samedi.","Blades, foam, waxes, towels: the drawer no longer runs empty on a Saturday.","Cuchillas, espuma, ceras, toallas: el cajón ya no se vacía un sábado.","الشفرات والرغوة والشمع والمناشف: لم يعد الدرج يفرغ يوم السبت."),
 rp=N("Le client reçoit un mot la veille, et un autre une heure avant le fauteuil.","The client gets a note the day before, and another an hour before the chair.","El cliente recibe un aviso la víspera y otro una hora antes del sillón.","يتلقى الزبون تذكيرًا في اليوم السابق وآخر قبل الموعد بساعة.")),
M(s='automobile',n='Automobile',opt='Garage',p='p-garage',demo='demo-garage',bot='garage',c='#F6BE0A',d='#0F2226',l='#FFE28A',sur='#0F2226',lien='#7A5B00',pap='#FAF7EC',pa2='#EFE8CF',enc='#0F2226',vif='#FFD23C',ph='1771340012319-0b4fca008b54',calc=(30,5,3,180),
 st=N("Filtres, plaquettes, huile : la pièce est là quand la voiture monte sur le pont.","Filters, brake pads, oil: the part is there when the car goes up on the lift.","Filtros, pastillas, aceite: la pieza está cuando el coche sube al elevador.","الفلاتر والفرامل والزيت: القطعة موجودة حين تصعد السيارة على الرافعة."),
 rp=N("Le client sait la veille à quelle heure déposer ses clés, et le jour même quand la voiture est prête.","The customer knows the day before when to drop off the keys, and on the day when the car is ready.","El cliente sabe la víspera a qué hora dejar las llaves, y el mismo día cuándo está listo el coche.","يعرف الزبون في اليوم السابق متى يسلّم المفاتيح، وفي اليوم نفسه متى تصبح السيارة جاهزة.")),
M(s='clinique',n='Clinique',opt='Clinique vétérinaire',p='p-veto',demo='demo-veterinaire',bot='veto',c='#14603C',d='#0A3D25',l='#86CFA8',sur='#fff',lien='#14603C',pap='#EEF6F1',pa2='#D6E8DD',enc='#0A2A1B',vif='#A8EBC5',ph='1630438994394-3deff7a591bf',calc=(50,3,5,60),
 st=N("Vaccins, antiparasitaires, pansements : le seuil prévient avant la rupture.","Vaccines, parasite treatments, dressings: the threshold warns you before you run out.","Vacunas, antiparasitarios, vendajes: el umbral avisa antes de la rotura.","اللقاحات ومضادات الطفيليات والضمادات: ينبهك الحد قبل النفاد."),
 rp=N("La famille reçoit un mot la veille, avec les consignes à jeun, et un autre le matin.","The family gets a note the day before, with fasting instructions, and another in the morning.","La familia recibe un aviso la víspera, con las instrucciones de ayuno, y otro por la mañana.","تتلقى العائلة تذكيرًا في اليوم السابق مع تعليمات الصيام، وآخر في الصباح.")),
M(s='floral',n='Floral',opt='Fleuriste',p='p-fleur',demo='demo-fleuriste',bot='fleuriste',c='#5F2D86',d='#3E1A5C',l='#C6A1E4',sur='#fff',lien='#5F2D86',pap='#F6F0FA',pa2='#E6D8F0',enc='#24103A',vif='#E3C2FF',ph='1616983860713-4634026e83dd',calc=(30,4,4,55),
 st=N("Tiges, papiers, rubans : une fleur épuisée ne se vend plus, et la commande du matin est prête.","Stems, paper, ribbons: a sold-out flower is no longer on sale, and the morning order is ready.","Tallos, papeles, cintas: una flor agotada deja de venderse, y el pedido de la mañana está listo.","السيقان والأوراق والأشرطة: الزهرة النافدة لا تُباع، وطلب الصباح جاهز."),
 rp=N("Le client reçoit un mot la veille de la livraison, et un autre quand le bouquet part.","The customer gets a note the day before delivery, and another when the bouquet leaves.","El cliente recibe un aviso la víspera de la entrega y otro cuando sale el ramo.","يتلقى الزبون تذكيرًا قبل التسليم بيوم، وآخر عند خروج الباقة.")),
M(s='habitat',n='Habitat',opt='Artisan',p='p-art',demo='demo-artisan',bot='artisan',c='#0E5670',d='#083A4C',l='#86C5DC',sur='#fff',lien='#0E5670',pap='#ECF4F7',pa2='#D3E4EB',enc='#08252F',vif='#A6E3F8',ph='1646640381839-02748ae8ddf0',calc=(15,5,4,190),
 st=N("Joints, robinets, disjoncteurs : vous savez ce qu'il y a dans le camion avant de partir.","Seals, taps, circuit breakers: you know what is in the van before you leave.","Juntas, grifos, disyuntores: sabe lo que hay en la furgoneta antes de salir.","الحشيات والحنفيات والقواطع: تعرف ما في الشاحنة قبل الانطلاق."),
 rp=N("Le client reçoit l'heure de passage la veille, et un mot quand vous partez.","The customer gets the visit time the day before, and a note when you set off.","El cliente recibe la hora de la visita la víspera y un aviso cuando usted sale.","يتلقى الزبون موعد الزيارة في اليوم السابق، وتنبيهًا عند انطلاقك.")),
]

# ---------- logos ----------
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
def nomme(txt):
    f=TTFont(os.environ.get('RUBIK','/tmp/claude-0/s/987402276886/scratchpad/rub/node_modules/@fontsource/rubik/files/rubik-latin-800-normal.woff2'));g=f.getGlyphSet();c=f.getBestCmap();x=212;k=54/f['head'].unitsPerEm;o=''
    for ch in txt:
        n=c[ord(ch)];p=SVGPathPen(g);g[n].draw(p);o+=f'<path transform="translate({x:.1f} 164) scale({k:.4f} -{k:.4f})" d="{p.getCommands()}"/>';x+=g[n].width*k
    return o
def logo(m,sombre=False):
    s=L('logo/quadria-studio.svg');i=s.index('<path transform="translate(213.00 162)');j=s.index('</g>',i)
    s=s[:i]+'</g><g fill="%s">'%(m['vif'] if sombre else m['lien'])+nomme(m['n'])+s[j:]
    main=m['c'];dark=m['enc'] if not sombre else m['pa2']
    s=s.replace('#6E80EA',m['l']).replace('#2F44C8',main if not sombre or m['s']=='automobile' else m['l']).replace('fill="#0F1B3D"/>',f'fill="{dark}"/>',1)
    if sombre:s=s.replace(m['l'],m['pap'],1)
    s=s.replace('<g fill="#0F1B3D">','<g fill="%s">'%('#fff' if sombre else m['enc'])).replace('Quadria Studio','Quadria '+m['n'])
    return s
for m in ME:
    W(f"logo/{m['s']}.svg",logo(m));W(f"logo/{m['s']}-sombre.svg",logo(m,True))

# ---------- blocs communs ----------
def vol(i,t,c,ouvert=False,etat=None):
    return f'<details class="vol"{" id="+chr(34)+i+chr(34) if i else ""}{" open" if ouvert else ""}><summary>{nbsp(t[0])}<small>{nbsp(t[1])}</small>{etat or ""}</summary><div class="vol-c">{c}</div></details>\n'
def calcul(v):
    def ch(i,q,u,mi,ma,st,x):return f'<div class="field"><label for="{i}">{q}</label><div class="stp"><button type="button" data-p="-1" aria-label="Moins">−</button><input type="number" inputmode="numeric" id="{i}" min="{mi}" max="{ma}" step="{st}" value="{x}"><button type="button" data-p="1" aria-label="Plus">+</button><span>{u}</span></div></div>'
    return '<div class="cal"><form onsubmit="return false" novalidate>'+ch('c-msg','Combien de messages recevez-vous par semaine ?','messages par semaine',1,500,5,v[0])+ch('c-miss',"Sur 10 messages, combien attendent plus d'une heure votre réponse ?",'sur 10',0,10,1,v[1])+ch('c-conv','Sur 10 personnes qui vous écrivent, combien finissent par réserver ?','sur 10',0,10,1,v[2])+ch('c-cart','Combien dépense un client en moyenne chez vous ?','€',5,20000,10 if v[3]<500 else 100,v[3])+'''</form>
<div aria-live="polite"><ol class="ch"><li><b id="k1"></b><span>messages par mois</span></li><li><b id="k2"></b><span>attendent trop longtemps</span></li><li><b id="k3"></b><span>auraient réservé chez vous</span></li><li><b id="k4"></b><span>ce que dépense chacun</span></li></ol>
<div class="result-num" id="r-num"></div><p>de chiffre d'affaires qui vous échappe chaque mois, à peu près.</p><p class="compare" id="r-cmp"></p>'''+f'<a class="btn btn-saffron" href="{CAL}" {EXT}>Récupérer ces clients</a><p class="fine">Un mois compte un peu plus de 4 semaines. Le total est arrondi à la dizaine. C\'est une estimation, pas une promesse de résultat.</p></div></div>'
BILAN=f'''<div class="deux"><div class="boite"><h3>Le bilan offert</h3><div class="px">Offert</div><ul><li><span>Fiche Google et avis clients</span></li><li><span>Votre score sur 100</span></li><li><span>Vos 3 problèmes les plus urgents</span></li><li><span>Refait tous les 3 mois si vous êtes client, pour voir l'évolution</span></li></ul><a class="btn btn-primary" href="https://audit-ia-quadria.vercel.app" {EXT}>Faire mon bilan</a></div>
<div class="boite b"><h3>Le bilan approfondi</h3><div class="px">500&nbsp;€</div><ul><li><span>5 concurrents de votre quartier comparés : offres, prix, avis</span></li><li><span>Ce que vos clients disent de vous, classé par thème</span></li><li><span>Un plan d'action daté, expliqué de vive voix</span></li></ul><a class="btn btn-saffron" href="{CAL}" {EXT}>En parler 15 minutes</a></div></div>
<p style="margin-top:22px;padding:0">Besoin d'une vraie étude, avec entretiens et questionnaires&nbsp;? Elle est menée par une chercheuse en marketing, sur devis.</p>'''
STEPS=sec('<div class="steps">','\n  </div>\n</section>');PROM=sec('<ul class="promises">','\n    </div>');FAQ=sec('<div class="faq-list">','\n  </div>\n</section>')
TAR=sec('<section id="tarifs">','</section>')+'</section>'
TAR=TAR[TAR.index('<div class="plans two">'):TAR.rindex('\n  </div>\n</section>')]
VT=["Un prix pour démarrer, puis 49 € par mois.",N("Site complet, assistant seul, options : tout est écrit. Sans engagement.","Full website, assistant only, options: it is all written down. No commitment.","Web completa, solo asistente, opciones: todo está escrito. Sin compromiso.","موقع كامل أو مساعد فقط أو خيارات: كل شيء مكتوب. بلا التزام.")]
YL='<p class="your-loss"><span id="r-loss">Vous ne savez pas ce que vous coûtent les messages sans réponse&nbsp;?</span> <a href="#pertes">Faire le calcul</a></p>'
i=TAR.index('<p class="demo-note"><strong>');TAR=TAR[:i]+'''<div class="total"><strong style="font:700 22px var(--display)">Ce que vous payez chaque mois</strong><p><span>Assistant et rapport</span><b>49&nbsp;€</b></p><p><span>Publications, si vous prenez l'option</span><b>+ 79&nbsp;€</b></p><p><span>Avec l'option</span><b>128&nbsp;€</b></p><small>Ces publications sont gratuites à diffuser. La publicité payante n'est pas comprise : si vous en voulez, son budget va directement à Meta ou à Google.</small></div>
    '''+TAR[i:]
FIN=(sec('<section class="final">','</section>')+'</section>').replace(' ?</h2>','&nbsp;?</h2>')
PIED=src[src.index('<footer>'):src.index('<script>',src.index('<footer>'))]
LANGS=sec('<label class="site-lang">','</label>')+'</label>'
JS='<script src="/textes.js?1"></script><script src="/commun/q.js?1"></script><script src="/commun/stats.js" defer></script>\n'
FONTS=sec('<link rel="preconnect" href="https://fonts.googleapis.com">','<style>')

# ---------- accueil ----------
h=src;hd=h[:h.index('<style>')]+'<link rel="stylesheet" href="/commun/q.css?1">\n</head>\n<body>\n\n'
nv=sec('<nav id="nav">','</nav>')+'</nav>\n'
a=nv.index('<a href="#services">');b=nv.index('<label class="site-lang">');nv=nv[:a]+'<a href="#metiers">Mon métier</a>\n      <a href="#bilan">Bilan</a>\n      <a href="#tarifs">Tarifs</a>\n      <a href="#faq">Questions</a>\n      '+nv[b:]
he=sec('<header class="hero">','</header>')+'</header>\n'
a=he.index('<div class="missed"');b=he.index('<p class="lead">');he=he[:a]+he[b:]
he=re.sub(r'<p class="lead">.*?</p>',lambda _:f'<p class="lead">{ACC1}</p>',he,count=1)
a=he.index('<div class="hero-ctas">');b=he.index('<div class="hero-proof">');he=he[:a]+f'<div class="hero-ctas">\n        <a class="btn btn-primary" href="#metiers">Voir pour mon métier</a>\n        <a class="btn btn-ghost" href="{CAL}" {EXT}>Réserver une démo gratuite</a>\n      </div>\n      '+he[b:]
def h3(m):return re.search(r'<h3>(.*?)</h3>',sec(f'id="{m["p"]}"','<ul>')).group(1)
opts=''.join(f'<option value="{m["s"]}">{escape(m["opt"])}</option>' for m in ME)
donnees={m['s']:[m['n'],h3(m),m['demo'],m['c'],m['sur'],m['pap']] for m in ME}
choix=f'''<section class="choix" id="metiers"><div class="wrap choix-in"><div><h2>Quel est votre métier&nbsp;?</h2><p class="lead" style="margin-top:18px">Chaque métier a sa propre maison chez Quadria : ses outils, ses mots et ses démonstrations.</p>
<select id="metier" aria-label="Quel est votre métier ?"><option value="">Choisir dans la liste</option>{opts}</select></div>
<div class="carte vide" id="carte" aria-live="polite"><img src="/logo/symbole.svg" alt="" width="110" height="110"><p>Votre maison s'affiche ici.</p></div></div></section>
'''
vols='<section class="volets" style="padding-top:88px"><div class="wrap">\n'+vol('tarifs',VT,TAR+YL)+vol('pertes',VP,calcul((40,3,3,80)))+vol('bilan',VB,BILAN)+vol('comment',VC,STEPS)+vol('engagements',VG,PROM)+vol('faq',VF,FAQ)+'</div></section>\n'
acc=f'''<script>const MAISONS={json.dumps(donnees,ensure_ascii=False)};
function maison(){{const v=$('metier').value,m=MAISONS[v],c=$('carte');if(!m)return;c.className='carte';c.style.cssText=`background:${{m[5]}};--majorelle:${{m[3]}};--majorelle-deep:${{m[3]}};--sur:${{m[4]}}`;
 c.innerHTML=`<img src="/logo/${{v}}.svg" alt="Quadria ${{m[0]}}" width="206" height="64"><h3>${{m[1]}}</h3><div class="hero-ctas"><a class="btn btn-primary" href="/${{v}}/">Entrer</a><a class="btn btn-ghost" href="/${{m[2]}}/">Voir un site d'exemple</a></div>`;
 if(LANG!=='fr')c.querySelectorAll('h3,a').forEach(e=>{{e.firstChild.__fr=e.textContent;e.textContent=tr(e.textContent)||e.textContent}})}}
$('metier').onchange=()=>{{maison();$('carte').scrollIntoView({{block:'nearest'}})}};
{L('_build/conv.js').replace("play('fr');","")}
window.surLangue=l=>{{maison();if(CONV[l]){{document.querySelectorAll('.langs button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.lang===l));play(l)}}}};play('fr')</script>
</body>
</html>
'''
acc=re.sub(r"let autoCycle.*?\n|\(async\(\)=>\{const order.*?\n",'',acc).replace('autoCycle=false;','')
W('index.html',hd+nv+he+choix+vols+FIN+PIED+JS+acc)

# ---------- pages métier ----------
for m in ME:
    P=sec(f'id="{m["p"]}"','</div></div>\n    </div>' if False else '<div class="quote">')
    titre=h3(m);lead=re.search(r'<p class="lead">(.*?)</p>',P).group(1);li=[x for x in re.findall(r'<li>(.*?)</li>',P) if 'soon' not in x]
    i=src.index('<div class="quote">',src.index(f'id="{m["p"]}"'));quote=src[i:src.index('</div></div>',i)+6]+'</div>'
    ok='<br><span class="etat">Disponible</span>';de='<br><span class="etat p">Démonstration à essayer</span>';pr='<br><span class="etat p">En préparation</span>'
    bot=f'<a class="btn btn-primary" href="https://typebot.co/quadria-demo-{m["bot"]}" {EXT}>Parler à un assistant</a>' if m['bot'] else ''
    ou=f'<a class="btn btn-primary" href="/outils/?m={m["s"]}">Essayer les outils</a>'
    vo=lambda t,x,e:f'<details class="vol"><summary>{nbsp(t)}{e}</summary><div class="vol-c">{x}</div></details>\n'
    ps=lambda *a:''.join(f'<p>{nbsp(x)}</p>' for x in a)
    k=lambda d:next(x for x in T if x.startswith(d))
    outils=vo("Ne plus perdre un message, même à 22 h",ps(k("L'assistant répond, donne"))+bot,ok)
    if m['st']:outils+=vo("Savoir ce qu'il reste, sans compter",ps(m['st'],k("Un produit utilisé"))+ou,de)
    outils+=vo("Un rendez-vous rappelé la veille, et le jour même",ps(m['rp'],k("Aujourd'hui, le message"))+ou,de)
    if m['s']=='immo':outils+=vo(k("Vous avez déjà un site"),ps(k("Un onglet Visiter"))+'<a class="btn btn-primary" href="/demo-immobilier/#visite">Voir la visite</a>',de)
    outils+=vo("Et ceux qui préfèrent appeler ?",ps(k("Un appel manqué")),pr)
    st=f":root{{--paper:{m['pap']};--paper-2:{m['pa2']};--ink:{m['enc']};--majorelle:{m['c']};--majorelle-deep:{m['d']};--saffron:{m['vif']};--sur:{m['sur']};--lien:{m['lien']};--line:{m['pa2']};--ink-2:color-mix(in srgb,{m['enc']} 76%,#fff);--ink-3:color-mix(in srgb,{m['enc']} 66%,#fff)}}.wa-float{{background:#25D366}}"
    if m['sur']!='#fff':st+='.btn-primary:hover{background:var(--ink);color:#fff}.mh .btn-a{background:var(--ink);color:#fff}'
    desc=re.sub('<[^>]+>','',lead).replace('&nbsp;',' ')
    n='Quadria '+m['n']
    nvm=nv.replace('<a href="#" class="logo" aria-label="Quadria Studio, accueil">',f'<a href="#" class="logo" aria-label="{n}">').replace('/logo/quadria-studio.svg',f'/logo/{m["s"]}.svg').replace('alt="Quadria Studio"',f'alt="{n}"').replace('<a href="#metiers">Mon métier</a>','<a href="#outils">Vos outils</a>')
    pied=PIED.replace('/logo/quadria-studio-fond-sombre.svg',f'/logo/{m["s"]}-sombre.svg').replace('alt="Quadria Studio" width="180"',f'alt="{n}" width="180"').replace('<a href="#" data-dialog="d-legal">','<a href="/#metiers">Toutes les maisons Quadria</a>\n        <a href="#" data-dialog="d-legal">',1)
    photo=f'https://images.unsplash.com/photo-{m["ph"]}?w=1300&h=1100&fit=crop&q=70&auto=format'
    page=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{n}</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="/logo/symbole.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/logo/apple-touch-icon.png">
<link rel="canonical" href="https://quadria.studio/{m['s']}/">
<meta property="og:type" content="website"><meta property="og:url" content="https://quadria.studio/{m['s']}/"><meta property="og:title" content="{n}"><meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="https://quadria.studio/{m['demo']}/apercu.jpg?3"><meta name="twitter:card" content="summary_large_image">
{FONTS}<link rel="stylesheet" href="/commun/q.css?1"><style>{st}</style>
</head>
<body class="page-m">
{nvm}<header class="mh"><div class="mh-t"><h1>{titre}</h1><p class="lead">{lead}</p><div class="hero-ctas"><a class="btn btn-a" href="/{m['demo']}/">Voir la démonstration</a><a class="btn btn-b" href="{CAL}" {EXT}>Réserver une démo gratuite</a></div></div>
<div class="mh-p" style="background-image:url('{photo}')">{quote}</div></header>
<section style="padding-bottom:0"><div class="wrap"><ul class="liste" style="margin-top:0">{''.join(f'<li>{x}</li>' for x in li)}</ul></div></section>
<section id="outils"><div class="wrap"><h2>Une journée plus légère, outil par outil</h2><p class="lead" style="margin:18px 0 40px">Tout n'est pas prêt, et on vous le dit : chaque outil porte son état.</p>
{outils}<p style="margin-top:22px" class="lead">Le stock et les rappels s'installent avec votre site. Leur prix est annoncé avant de commencer.</p></div></section>
<section class="volets"><div class="wrap">
{vol('tarifs',VT,TAR+YL)}{vol('pertes',VP,calcul(m['calc']))}{vol('bilan',VB,BILAN)}{vol('comment',VC,STEPS)}{vol('engagements',VG,PROM)}{vol('faq',VF,FAQ)}</div></section>
{FIN}
{pied}{JS}</body>
</html>
'''
    W(m['s']+'/index.html',page)

W('commun/q.css',L('_build/base.css')+L('_build/plus.css'))
rows=json.loads(L('_build/textes.json'));rows.update(T);W('textes.js','window.TEXTES='+json.dumps(rows,ensure_ascii=False)+';')

# ---------- contrôle : tout texte affiché a ses traductions ----------
from html.parser import HTMLParser
nm=lambda t:t.replace('\u00a0',' ').replace('\u202f',' ').strip()
K={nm(k) for k in rows}
class C(HTMLParser):
    def __init__(s):super().__init__();s.z=0;s.m=set();s.st=[]
    def handle_starttag(s,t,a):
        if t in('meta','link','img','input','br','path','polygon','rect'):return
        d=dict(a);s.st.append(t in('script','style','svg','head') or 'notranslate' in d.get('class','') or d.get('class','') in('langs','wa-head') or d.get('id')=='wa-body')
    def handle_endtag(s,t):
        if s.st and t not in('path','polygon','rect'):s.st.pop()
    def handle_data(s,t):
        t=nm(t)
        if t and not any(s.st) and t not in K and re.search('[a-zà-ü]{2}',t):s.m.add(t)
for p in['index.html']+[m['s']+'/index.html' for m in ME]:
    c=C();c.feed(L(p));print(p,len(L(p))//1024,'ko',c.m or '')

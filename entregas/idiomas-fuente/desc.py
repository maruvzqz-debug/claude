import os
O='/home/user/claude/entregas/'
C='📲 WhatsApp +54 9 11 2392-1812\n@maruvazquez.keymex'
CF={'en':"""🏛️ What is CONFOTUR? The Dominican council that gives tax incentives to tourism projects (Law 158-01).
What's in it for you? The first buyer may be exempt from:
✅ the 3% transfer tax
✅ the annual property tax (IPI), for up to 15 years""",
'fr':"""🏛️ CONFOTUR, c'est quoi ? Le conseil dominicain qui accorde des avantages fiscaux aux projets touristiques (loi 158-01).
Quel avantage pour vous ? Le premier acheteur peut être exonéré :
✅ des 3 % de droits de mutation
✅ de l'impôt foncier annuel (IPI), pendant 15 ans maximum""",
'ru':"""🏛️ Что такое CONFOTUR? Это доминиканский совет, который даёт налоговые льготы туристическим проектам (закон 158-01).
В чём ваша выгода? Первый покупатель может быть освобождён:
✅ от 3% налога на переход права
✅ от ежегодного налога на недвижимость (IPI), сроком до 15 лет"""}
W={'en':"The CONFOTUR benefit depends on the project's resolution and on each case: check with your lawyer.",'fr':"L'avantage CONFOTUR dépend de la résolution du projet et de chaque cas : vérifiez avec votre avocat.",'ru':"Льгота CONFOTUR зависит от резолюции проекта и конкретного случая: уточните у своего юриста."}
G={'en':'Area reference only, not a guaranteed return.','fr':"Ce sont des références du secteur, pas un revenu garanti.",'ru':'Это ориентир по району, а не гарантированный доход.'}
CC={'en':"📍 Why does Cap Cana matter so much? It's a private city of more than 25,000 acres, with beach, marina and golf, about 15 minutes from Punta Cana airport.",'fr':"📍 Pourquoi Cap Cana compte-t-il autant ? C'est une ville privée de plus de 10 000 hectares, avec plage, marina et golf, à environ 15 minutes de l'aéroport de Punta Cana.",'ru':"📍 Почему Кап-Кана так важна? Это частный город площадью более 10 000 гектаров, с пляжем, мариной и гольфом, примерно в 15 минутах от аэропорта Пунта-Каны."}
D={}
D['blend-bayahibe']={'en':f"""One apartment. Two rentals. 🌴

📍 Blend, in Bayahíbe, Dominican Republic. 650 meters from the beach and 15 minutes from La Romana airport.

Its Flex units have 3 bedrooms and 2 kitchens: use the whole place, or rent out each part separately.

1️⃣ Long-term rental: in Bayahíbe, furnished apartments are listed from US$ 700 a month.
2️⃣ Short-term rental: on Airbnb, the most popular places in Bayahíbe average US$ 87 a night.

{CF['en']}
On a US$ 86,539 studio, that 3% alone is US$ 2,596.

💰 Studios from US$ 86,539 · Flex unit, 127.72 m² (1,375 sq ft): US$ 251,103
💳 Financing plans available: ask me for the details
🗓️ Estimated delivery: November 2028

One rental, or two? Comment BLEND and let's see which unit suits you.
{C}

Ref. 1055 · KEYMEX Caribe
Illustrative images. Prices and availability subject to change. Rents: Inmobiliaria Bayahibe (Dec. 2026) and Airbnb (Dec. 2026). {G['en']} {W['en']}

#Bayahibe #DominicanRepublic #CaribbeanRealEstate #InvestInDR #KEYMEX""",
'fr':f"""Un seul appartement. Deux locations. 🌴

📍 Blend, à Bayahibe, en République dominicaine. À 650 mètres de la plage et à 15 minutes de l'aéroport de La Romana.

Ses unités Flex ont 3 chambres et 2 cuisines : utilisez tout l'appartement, ou louez chaque partie séparément.

1️⃣ Location longue durée : à Bayahibe, des appartements meublés sont proposés dès US$ 700 par mois.
2️⃣ Location saisonnière : sur Airbnb, les logements les plus prisés de Bayahibe coûtent en moyenne US$ 87 la nuit.

{CF['fr']}
Pour un studio à US$ 86 539, rien que ces 3 % représentent US$ 2 596.

💰 Studios dès US$ 86 539 · Unité Flex de 127,72 m² : US$ 251 103
💳 Plans de financement : demandez-moi le détail
🗓️ Livraison estimée : novembre 2028

Une location, ou deux ? Commentez BLEND et voyons quelle unité vous convient.
{C}

Réf. 1055 · KEYMEX Caribe
Images d'illustration. Prix et disponibilités susceptibles de changer. Loyers : Inmobiliaria Bayahibe (déc. 2026) et Airbnb (déc. 2026). {G['fr']} {W['fr']}

#Bayahibe #RepubliqueDominicaine #ImmobilierCaraibes #InvestirALEtranger #KEYMEX""",
'ru':f"""Одна квартира. Два дохода от аренды. 🌴

📍 Blend, Байяибе, Доминиканская Республика. 650 метров до пляжа и 15 минут до аэропорта Ла-Романа.

В квартирах Flex 3 спальни и 2 кухни: пользуйтесь всей квартирой или сдавайте каждую часть отдельно.

1️⃣ Долгосрочная аренда: в Байяибе квартиры с мебелью сдаются от US$ 700 в месяц.
2️⃣ Посуточная аренда: на Airbnb самое популярное жильё в Байяибе стоит в среднем US$ 87 за ночь.

{CF['ru']}
Для студии за US$ 86 539 одни только эти 3% — это US$ 2 596.

💰 Студии от US$ 86 539 · Квартира Flex, 127,72 м²: US$ 251 103
💳 Есть планы рассрочки: спросите меня о деталях
🗓️ Сдача ориентировочно: ноябрь 2028

Одна аренда или две? Напишите BLEND в комментариях, и подберём подходящий вариант.
{C}

Код 1055 · KEYMEX Caribe
Изображения иллюстративные. Цены и наличие могут измениться. Аренда: Inmobiliaria Bayahibe (дек. 2026) и Airbnb (дек. 2026). {G['ru']} {W['ru']}

#Байяибе #Доминикана #НедвижимостьДоминикана #ИнвестицииВНедвижимость #KEYMEX"""}
D['volare-cap-cana']={'en':f"""Buying in Cap Cana without paying this tax. Is it possible? 🌴

It can be, if the project is CONFOTUR-eligible.

{CF['en']}
On a US$ 194,750 unit, that 3% alone is over US$ 5,800.

🏢 The project is Volare at Cap Cana: 1 and 2-bedroom apartments.

{CC['en']}

1️⃣ Long-term rental: in the area, furnished 1-bedroom apartments are listed from US$ 1,099 a month.
2️⃣ Short-term rental: the rate is around US$ 180 a night.

💰 From US$ 194,750
🗓️ Estimated delivery: 2028

💳 Standard payment plan:
• Reservation: US$ 5,000
• 20% at signing
• 50% during construction
• 30% on delivery

To live in, or to rent out? Comment VOLARE and I'll send you the available units.
{C}

Ref. 1039 · KEYMEX Caribe
Illustrative images. Price list as of Nov. 3, 2026, subject to change. Payment plan published on keymexcaribe.com (ref. 2034), subject to change. Rents: KEYMEX Caribe, ref. 3412, and Evalúa (Dec. 2026). {G['en']} {W['en']}

#CapCana #PuntaCana #PuntaCanaRealEstate #DominicanRepublic #KEYMEX""",
'fr':f"""Acheter à Cap Cana sans payer cet impôt. Est-ce possible ? 🌴

Ça peut l'être, si le projet est éligible CONFOTUR.

{CF['fr']}
Pour un appartement à US$ 194 750, rien que ces 3 % représentent plus de US$ 5 800.

🏢 Le projet : Volare at Cap Cana, des appartements d'une et deux chambres.

{CC['fr']}

1️⃣ Location longue durée : dans le secteur, des appartements d'une chambre, meublés, sont proposés dès US$ 1 099 par mois.
2️⃣ Location saisonnière : le tarif tourne autour de US$ 180 la nuit.

💰 À partir de US$ 194 750
🗓️ Livraison estimée : 2028

💳 Plan de paiement standard :
• Réservation : US$ 5 000
• 20 % à la signature
• 50 % pendant les travaux
• 30 % à la livraison

Pour y vivre, ou pour louer ? Commentez VOLARE et je vous envoie les unités disponibles.
{C}

Réf. 1039 · KEYMEX Caribe
Images d'illustration. Tarifs au 3/11/2026, susceptibles de changer. Plan de paiement publié sur keymexcaribe.com (réf. 2034), susceptible de changer. Loyers : KEYMEX Caribe, réf. 3412, et Evalúa (déc. 2026). {G['fr']} {W['fr']}

#CapCana #PuntaCana #RepubliqueDominicaine #InvestissementImmobilier #KEYMEX""",
'ru':f"""Купить в Кап-Кане и не платить этот налог. Это возможно? 🌴

Возможно, если проект подходит под CONFOTUR.

{CF['ru']}
Для квартиры за US$ 194 750 одни только эти 3% — это более US$ 5 800.

🏢 Проект — Volare at Cap Cana: квартиры с одной и двумя спальнями.

{CC['ru']}

1️⃣ Долгосрочная аренда: в этом районе квартиры с одной спальней и мебелью сдаются от US$ 1 099 в месяц.
2️⃣ Посуточная аренда: ставка составляет около US$ 180 за ночь.

💰 От US$ 194 750
🗓️ Сдача ориентировочно: 2028

💳 Стандартный план оплаты:
• Бронь: US$ 5 000
• 20% при подписании
• 50% во время строительства
• 30% при сдаче

Для себя или для аренды? Напишите VOLARE в комментариях, и я пришлю доступные варианты.
{C}

Код 1039 · KEYMEX Caribe
Изображения иллюстративные. Прайс-лист от 03.11.2026, возможны изменения. План оплаты опубликован на keymexcaribe.com (код 2034), возможны изменения. Аренда: KEYMEX Caribe, код 3412, и Evalúa (дек. 2026). {G['ru']} {W['ru']}

#КапКана #ПунтаКана #Доминикана #НедвижимостьЗаРубежом #KEYMEX"""}
D['terrenos-cap-cana']={'en':f"""This lot is empty. And that's the best thing about it. 🌴

{CC['en']} Its Punta Espada course, by Jack Nicklaus, ranks among the best in the Caribbean.

And here, you design the villa:

⛳ Las Iguanas: 720, 725 and 728 m² (from 7,750 sq ft), facing the golf practice range. Up to 2 levels and 5 bedrooms. US$ 350,000 each.
💧 Golden Lake: 1,557 and 1,620 m² (from 16,750 sq ft), facing the lake. Up to 2 levels and 6 bedrooms. From US$ 825,000.

And the rent, once built?
1️⃣ Short-term: in Cap Cana, a villa with 4 or more bedrooms averages US$ 481 a night.
2️⃣ Long-term: one tenant, one contract, one payment a month.

{CF['en']}
On a US$ 350,000 lot, that 3% alone is US$ 10,500.

Golf, or lake? Comment CAP CANA and I'll send you the site plan.
{C}

Ref. 1046 · KEYMEX Caribe
Illustrative drawings and images. July 2026 price list, subject to change. Nightly rate: Evalúa estimate (Dec. 2026). {G['en']} {W['en']}

#CapCana #PuntaCana #LandForSale #CaribbeanRealEstate #KEYMEX""",
'fr':f"""Ce terrain est vide. Et c'est son plus grand atout. 🌴

{CC['fr']} Son golf Punta Espada, de Jack Nicklaus, figure parmi les meilleurs des Caraïbes.

Et ici, c'est vous qui imaginez la villa :

⛳ Las Iguanas : 720, 725 et 728 m², face au practice de golf. Jusqu'à 2 niveaux et 5 chambres. US$ 350 000 chacun.
💧 Golden Lake : 1 557 et 1 620 m², face au lac. Jusqu'à 2 niveaux et 6 chambres. Dès US$ 825 000.

Et les loyers, une fois la villa construite ?
1️⃣ Saisonnière : à Cap Cana, une villa de 4 chambres ou plus se loue en moyenne US$ 481 la nuit.
2️⃣ Longue durée : un locataire, un contrat, un paiement par mois.

{CF['fr']}
Pour un terrain à US$ 350 000, rien que ces 3 % représentent US$ 10 500.

Golf, ou lac ? Commentez CAP CANA et je vous envoie le plan.
{C}

Réf. 1046 · KEYMEX Caribe
Dessins et images d'illustration. Tarifs de juillet 2026, susceptibles de changer. Tarif par nuit : estimation d'Evalúa (déc. 2026). {G['fr']} {W['fr']}

#CapCana #PuntaCana #TerrainAVendre #RepubliqueDominicaine #KEYMEX""",
'ru':f"""Этот участок пуст. И это его главное достоинство. 🌴

{CC['ru']} Гольф-поле Punta Espada от Джека Никлауса входит в число лучших на Карибах.

А виллу здесь придумываете вы:

⛳ Las Iguanas: 720, 725 и 728 м², напротив тренировочного гольф-поля. До 2 этажей и 5 спален. US$ 350 000 каждый.
💧 Golden Lake: 1 557 и 1 620 м², у озера. До 2 этажей и 6 спален. От US$ 825 000.

А доход от аренды, когда вилла построена?
1️⃣ Посуточно: в Кап-Кане вилла с 4 и более спальнями стоит в среднем US$ 481 за ночь.
2️⃣ Долгосрочно: один арендатор, один договор, один платёж в месяц.

{CF['ru']}
Для участка за US$ 350 000 одни только эти 3% — это US$ 10 500.

Гольф или озеро? Напишите CAP CANA в комментариях, и я пришлю план участков.
{C}

Код 1046 · KEYMEX Caribe
Рисунки и изображения иллюстративные. Прайс-лист за июль 2026, возможны изменения. Ставка за ночь: оценка Evalúa (дек. 2026). {G['ru']} {W['ru']}

#КапКана #ПунтаКана #Доминикана #УчастокУМоря #KEYMEX"""}
D['playa-nueva-romana']={'en':f"""A villa in the Caribbean. Two ways to rent it out. 🌴

📍 Playa Nueva Romana, Dominican Republic, between San Pedro de Macorís and La Romana. A 1-minute walk from the beach.

1️⃣ Long-term rental: one tenant, one contract, one payment a month.
In the area, 3-bedroom villas are listed from US$ 2,200 a month.

2️⃣ Short-term rental: you charge by the night and use it whenever you want.
In the area, villas are listed from US$ 150 a night.

And this one works for both:
🛋️ Furnished
🛏️ 3 bedrooms and 3 bathrooms
🏊 Pool and garden
🚗 Parking for 4 cars
📐 280 m² built (3,014 sq ft), 748 m² lot (8,051 sq ft)
⛳ Community with 24-hour security, golf and beach club

💰 US$ 600,000, furniture included

Long-term or short-term? Comment CARIBBEAN and we'll run the numbers together.
{C}

Ref. 1056 · KEYMEX Caribe
Rents: prices listed by BIERA and Airbnb, checked in December 2026. {G['en']}

#DominicanRepublic #CaribbeanRealEstate #BeachVilla #VacationRental #KEYMEX""",
'fr':f"""Une villa aux Caraïbes. Deux façons de la louer. 🌴

📍 Playa Nueva Romana, République dominicaine, entre San Pedro de Macorís et La Romana. À 1 minute à pied de la plage.

1️⃣ Location longue durée : un locataire, un contrat, un paiement par mois.
Dans le secteur, les villas de 3 chambres sont proposées dès US$ 2 200 par mois.

2️⃣ Location saisonnière : vous louez à la nuit, et vous en profitez quand vous voulez.
Dans le secteur, des villas sont proposées dès US$ 150 la nuit.

Et celle-ci convient aux deux :
🛋️ Meublée
🛏️ 3 chambres et 3 salles de bains
🏊 Piscine et jardin
🚗 4 places de parking
📐 280 m² construits, 748 m² de terrain
⛳ Résidence avec sécurité 24 h/24, golf et club de plage

💰 US$ 600 000, meubles inclus

Longue durée, ou saisonnière ? Commentez CARAÏBES et nous ferons les calculs ensemble.
{C}

Réf. 1056 · KEYMEX Caribe
Loyers : prix publiés par BIERA et Airbnb, consultés en décembre 2026. {G['fr']}

#RepubliqueDominicaine #ImmobilierCaraibes #VillaAVendre #LocationSaisonniere #KEYMEX""",
'ru':f"""Вилла на Карибах. Два способа её сдавать. 🌴

📍 Плайя-Нуэва-Романа, Доминиканская Республика, между Сан-Педро-де-Макорис и Ла-Романа. 1 минута ходьбы до пляжа.

1️⃣ Долгосрочная аренда: один арендатор, один договор, один платёж в месяц.
В этом районе виллы с 3 спальнями сдаются от US$ 2 200 в месяц.

2️⃣ Посуточная аренда: вы получаете оплату за каждую ночь и отдыхаете там, когда хотите.
В этом районе виллы сдаются от US$ 150 за ночь.

И эта подходит для обоих вариантов:
🛋️ С мебелью
🛏️ 3 спальни и 3 ванные
🏊 Бассейн и сад
🚗 Место для 4 машин
📐 Дом 280 м², участок 748 м²
⛳ Комплекс с охраной 24/7, гольфом и пляжным клубом

💰 US$ 600 000, мебель включена

Долгосрочно или посуточно? Напишите КАРИБЫ в комментариях, и мы вместе всё посчитаем.
{C}

Код 1056 · KEYMEX Caribe
Аренда: цены опубликованы BIERA и Airbnb, данные за декабрь 2026. {G['ru']}

#Доминикана #НедвижимостьДоминикана #ВиллаУМоря #Карибы #KEYMEX"""}
for k,v in D.items():
    for l,t in v.items():
        assert t.count('#')==5;n=len(t.encode('utf-16-le'))//2
        os.makedirs(O+k+'/'+l,exist_ok=True);open(O+f'{k}/{l}/descripcion_{l}.md','w').write(t+'\n');print(k,l,n,'LARGO' if n>2200 else '')

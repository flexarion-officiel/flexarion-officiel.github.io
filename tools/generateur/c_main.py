from build import pic, BASE, ORG, LASTMOD, esc, social_rows
from c_devlogs import ARTICLES, AUTHORS, url as aurl, DATE, DATE_FR
import json

GAME = BASE + "/below-zero/#videogame"

def faq_block(qas, title="Questions fréquentes"):
    html = f'<section class="faq" aria-labelledby="faq"><h2 id="faq">{title}</h2>' + "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qas) + '</section>'
    import re
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in qas]}
    return html, ld

def article_cards(lst):
    out = '<div class="grid">'
    for a in lst:
        n, role = AUTHORS[a["author"]]
        out += f'''<article class="card">
{pic(a["img"], a["alt"], sizes="(max-width: 40rem) 92vw, 24rem")}
<h3><a href="{aurl(a)}">{a["short"]}</a></h3>
<p class="meta">Devlog n°{a["num"]} · <time datetime="{a["date"]}">{a["date_fr"]}</time> · {n}, {role.lower()}</p>
<p>{a["desc"]}</p>
</article>'''
    return out + '</div>'

PAGES = []

# ---------------- ACCUEIL ----------------
home_faq = [
 ("Qu'est-ce que Flexarion ?", "Flexarion est un studio indépendant de jeux vidéo de science-fiction basé à Aix-en-Provence. Fondé en 2022, il réunit huit personnes et conçoit des jeux narratifs où les décisions du joueur modifient directement l'univers du jeu."),
 ("Où se trouve le studio Flexarion ?", "Le studio est installé à Aix-en-Provence, dans les Bouches-du-Rhône (région Provence-Alpes-Côte d'Azur, France). La ville est aussi le décor de son jeu phare, Below Zero."),
 ("Quel est le jeu phare de Flexarion ?", "Son jeu phare s'appelle Below Zero. En 2156, une seconde ville identique à Aix-en-Provence est découverte sous la surface ; elle semble appartenir à l'année 2306. Le joueur incarne un jeune technicien que les habitants du futur connaissent déjà."),
 ("Quel genre de jeu vidéo développe Flexarion ?", "Le studio développe des jeux vidéo de science-fiction narratifs : aventure, exploration et énigmes de causalité temporelle, sans combat. Dans Below Zero, chaque action à Aix-en-Provence en 2156 peut modifier la ville futuriste de 2306."),
 ("Quand Flexarion a-t-il été créé ?", "Le studio a été créé en 2022 à Aix-en-Provence, à la suite d'une game jam."),
 ("Combien de personnes travaillent chez Flexarion ?", "L'équipe compte huit personnes : une directrice créative, Inès Valcourt, deux développeurs, un game designer, une artiste 3D, un character designer, une sound designer et un responsable communication."),
]
fh, fld = faq_block(home_faq)
cards = article_cards(ARTICLES[:3])
home = f'''
<section class="hero" aria-labelledby="titre">
<picture>
<source media="(max-width: 47.99rem)" srcset="/assets/img/flexarion-hero-deux-villes-aix-mobile.webp 540w" sizes="100vw" width="540" height="608">
{pic("flexarion-hero-deux-villes-aix", "Aix-en-Provence au crépuscule et, sous la roche, sa ville jumelle de 2306 illuminée de cyan : l'univers du studio Flexarion", lcp=True, sizes="100vw")}
</picture>
<div class="hero-txt">
<p class="kicker">Studio de jeux vidéo · Aix-en-Provence</p>
<h1 id="titre">Flexarion, le studio de science-fiction qui creuse sous la réalité</h1>
<p class="lead">Flexarion est un studio indépendant de jeux vidéo de science-fiction fondé en 2022 à Aix-en-Provence. Nous créons des expériences narratives immersives où chacune de vos décisions transforme l'univers du jeu. Et si la ville que vous connaissez par cœur avait une jumelle, deux siècles plus tard, juste sous vos pieds ?</p>
<p><a class="btn" href="/below-zero/">Découvrir Below Zero</a><a class="btn ghost" href="/studio/">Rencontrer le studio</a></p>
</div>
</section>
<div class="wrap">
<section aria-labelledby="positionnement">
<h2 id="positionnement">Ce qui rend Flexarion différent</h2>
<div class="prose">
<p>La plupart des jeux de science-fiction parlent de vaisseaux, de combats et de planètes lointaines. Nous avons choisi une autre voie : <strong>des récits de SF à hauteur humaine, où le joueur ne sauve pas la galaxie mais découvre une vérité</strong>. Nos jeux reposent sur trois piliers.</p>
</div>
<div class="grid">
<div class="card"><h3>Vos choix ont des conséquences</h3><p>Une porte laissée ouverte, une réparation bâclée, une promesse tenue : dans nos jeux, le moindre geste peut se propager et changer le monde. Pas de choix cosmétiques.</p></div>
<div class="card"><h3>Le mystère avant l'action</h3><p>Aucun combat, mais des énigmes, des indices et des personnages qui en savent plus que vous. Nous voulons éveiller la curiosité et faire douter de ce que l'on croit voir.</p></div>
<div class="card"><h3>Une SF ancrée en Provence</h3><p>Nos univers partent de lieux réels : les fontaines, les places et les sources chaudes d'Aix-en-Provence deviennent le décor d'une science-fiction inattendue, comme le montre notre <a href="/below-zero/carte-sextia/">carte de Sextia sous Aix</a>.</p></div>
</div>
</section>
<section aria-labelledby="jeu">
<h2 id="jeu">Notre jeu vidéo phare : Below Zero, de la SF entre 2156 et 2306</h2>
<div class="prose">
<p>En 2156, des travaux sous Aix-en-Provence mettent au jour une seconde ville, identique à celle de la surface, mais qui semble appartenir à l'année 2306. Vous incarnez Sacha Morel, un jeune technicien. Problème : les habitants de cette ville du futur vous connaissent déjà. En explorant les deux époques, vous comprenez qu'elles sont liées et que chaque action dans le présent modifie le futur.</p>
<p><a href="/below-zero/">Explorer Below Zero, notre jeu vidéo de science-fiction à Aix-en-Provence</a></p>
</div>
</section>
<section aria-labelledby="chiffres">
<h2 id="chiffres">Le studio en bref</h2>
<div class="facts"><dl>
<dt>Activité</dt><dd>Studio indépendant de jeux vidéo de science-fiction narratifs</dd>
<dt>Localisation</dt><dd>Aix-en-Provence (13), Provence-Alpes-Côte d'Azur, France</dd>
<dt>Création</dt><dd>2022</dd>
<dt>Équipe</dt><dd>8 personnes</dd>
<dt>Jeu phare</dt><dd><a href="/below-zero/">Below Zero</a> (en développement, PC)</dd>
</dl></div>
</section>
<section aria-labelledby="devlogs">
<h2 id="devlogs">Derniers devlogs</h2>
<p class="prose">Notre journal de développement raconte les coulisses de Below Zero, du level design au sound design.</p>
{cards}
<p><a class="btn ghost" href="/devlogs/">Lire tous les devlogs</a></p>
</section>
{fh}
</div>
'''
PAGES.append(dict(path="/", title="Flexarion | Studio de jeux vidéo SF à Aix-en-Provence",
  ogtitle="Flexarion, studio de jeux vidéo de science-fiction à Aix-en-Provence",
  desc="Flexarion, studio indépendant de jeux vidéo SF à Aix-en-Provence depuis 2022, crée Below Zero, jeu vidéo de science-fiction entre 2156 et 2306.",
  body=home, jsonld=[fld]))

# ---------------- STUDIO ----------------
team = [
 ("ines", "Inès Valcourt", "Directrice créative", "Elle définit l'univers et l'histoire de Below Zero. Ancienne scénariste de théâtre, elle a imaginé la ville souterraine en observant les fontaines d'Aix.",
  "Avatar illustré d'Inès Valcourt, directrice créative de Flexarion : cheveux bruns ondulés, lunettes rondes, col roulé bleu nuit et pendentif cyan"),
 ("theo", "Théo Marchetti", "Développeur gameplay", "Il programme les mécaniques de jeu et l'éditeur de causalité qui vérifie que chaque énigme a une solution.",
  "Avatar illustré de Théo Marchetti, développeur gameplay de Flexarion : cheveux châtains en bataille, barbe courte, sweat à capuche gris"),
 ("samira", "Samira Benali", "Développeuse moteur et outils", "Elle s'occupe du moteur, des performances et du système qui synchronise les deux villes à partir d'un plan unique.",
  "Avatar illustré de Samira Benali, développeuse moteur de Flexarion : longue queue de cheval brune, lunettes noires, blouson vert à écusson de puce électronique"),
 ("lucas", "Lucas Arnaud", "Game designer", "Il imagine les énigmes, les interactions et la boucle « observer, supposer, agir, vérifier ».",
  "Avatar illustré de Lucas Arnaud, game designer de Flexarion : cheveux roux bouclés, barbe, gilet moutarde et crayon glissé derrière l'oreille"),
 ("margaux", "Margaux Delorme", "Artiste 3D environnements", "Elle crée les environnements et les bâtiments d'Aix en 2156 et de Sextia en 2306.",
  "Avatar illustré de Margaux Delorme, artiste 3D de Flexarion : carré blond à frange, surchemise beige tachée de peinture"),
 ("yanis", "Yanis Okafor", "Character designer", "Il dessine les personnages, de Sacha Morel aux habitants du futur qui le reconnaissent.",
  "Avatar illustré de Yanis Okafor, character designer de Flexarion : dreadlocks courtes, barbe, pull bordeaux et stylo accroché au col"),
 ("elise", "Élise Fabre", "Sound designer", "Elle compose la musique et crée les effets sonores, de l'eau thermale aux échos de la cavité.",
  "Avatar illustré d'Élise Fabre, sound designer de Flexarion : chignon roux, taches de rousseur, casque audio autour du cou"),
 ("raphael", "Raphaël Costa", "Responsable communication", "Il s'occupe de la promotion du studio, des réseaux sociaux et des relations presse.",
  "Avatar illustré de Raphaël Costa, responsable communication de Flexarion : cheveux bruns coiffés, blazer bleu marine, smartphone à la main"),
]
team_html = "".join(f'''<article class="card member">
<img class="avatar" src="/assets/img/equipe-{k}-320.webp" srcset="/assets/img/equipe-{k}-160.webp 160w, /assets/img/equipe-{k}-320.webp 320w" sizes="8rem" width="160" height="160" alt="{esc(alt)}" loading="lazy" decoding="async">
<h3>{n}</h3>
<p class="role">{r}</p>
<p>{d}</p>
</article>''' for k, n, r, d, alt in team)
studio = f'''
<div class="wrap">
<p class="kicker">Le studio</p>
<h1>Le studio Flexarion : huit passionnés de jeu vidéo SF à Aix-en-Provence</h1>
<div class="prose">
<p class="lead">Flexarion est né en 2022 d'une conviction simple : la science-fiction la plus troublante n'est pas celle des étoiles lointaines, mais celle qui se cache sous nos pieds. Installé à Aix-en-Provence, notre studio indépendant réunit huit personnes autour d'un même goût pour les récits mystérieux et les choix qui comptent.</p>
</div>
<figure>
{pic("below-zero-key-art", "Key art de Below Zero, le jeu vidéo de science-fiction du studio Flexarion : un technicien face à une ville futuriste souterraine illuminée", lcp=True)}
<figcaption>Below Zero, le premier jeu vidéo de Flexarion.</figcaption>
</figure>
<section class="prose" aria-labelledby="histoire">
<h2 id="histoire">Notre histoire</h2>
<p>Tout commence lors d'une game jam organisée à Aix-en-Provence au printemps 2022. Trois participants, une future directrice créative et deux développeurs, y prototypent en quarante-huit heures un petit jeu où le joueur modifie un objet dans le présent pour en voir l'effet dans le futur. Le prototype est bancal, mais l'idée reste. Quelques mois plus tard, ils fondent Flexarion.</p>
<ol>
<li><strong>2022 :</strong> création du studio Flexarion à Aix-en-Provence par trois fondateurs.</li>
<li><strong>2023 :</strong> premiers prototypes de Below Zero et arrivée d'un game designer et d'une artiste 3D.</li>
<li><strong>2024 :</strong> l'équipe atteint huit personnes avec un character designer, une sound designer et un responsable communication.</li>
<li><strong>2025 :</strong> première tranche jouable de Below Zero couvrant le centre historique d'Aix et de Sextia.</li>
<li><strong>2026 :</strong> ouverture du site officiel et publication des premiers <a href="/devlogs/">devlogs</a>.</li>
</ol>
<p>Notre directrice créative revient sur ces années dans le <a href="/devlogs/creer-studio-jeu-video-aix/">devlog sur la création d'un studio de jeu vidéo indépendant à Aix-en-Provence</a>.</p>
<h2 id="vision">Notre vision</h2>
<p>Pour les amateurs de jeux vidéo narratifs, Flexarion est le studio de science-fiction qui propose des expériences immersives originales où les décisions du joueur influencent directement l'univers du jeu, là où beaucoup d'aventures de SF privilégient l'action, l'exploration spatiale ou les combats. Nous voulons surprendre, intriguer, et pousser chaque joueur à remettre en question sa perception de la réalité.</p>
<p>Nos jeux s'adressent aussi bien aux collégiens qui découvrent les jeux d'aventure entre amis, qu'aux lycéennes passionnées de lore et d'histoires à choix multiples, ou aux étudiants qui aiment décortiquer des systèmes complexes et des univers dystopiques.</p>
</section>
<section aria-labelledby="equipe">
<h2 id="equipe">L'équipe</h2>
<p class="prose">Huit métiers, une seule obsession : que chaque détail serve le mystère.</p>
<div class="grid team">{team_html}</div>
</section>
<section class="prose" aria-labelledby="aix">
<h2 id="aix">Pourquoi un studio de jeu vidéo à Aix-en-Provence ?</h2>
<p>Aix-en-Provence n'est pas seulement l'adresse du studio, c'est notre première source d'inspiration. La ville est née autour de sources d'eau chaude, il y a plus de deux mille ans, sous le nom d'Aquae Sextiae. Ses fontaines, ses places, le cours Mirabeau et la silhouette de la montagne Sainte-Victoire nourrissent directement les décors de nos jeux.</p>
<p>Travailler ici, c'est aussi profiter d'un écosystème vivant : universités, écoles du numérique et communauté régionale du jeu vidéo entre Aix et Marseille. C'est dans cette région que nous recrutons, testons nos prototypes et rencontrons nos premiers joueurs.</p>
<p>Pour découvrir comment la ville se transforme en terrain de jeu, lisez notre <a href="/devlogs/concevoir-deux-villes-aix-2156-2306/">devlog sur la conception des deux villes jumelles</a> et notre <a href="/devlogs/concevoir-sextia-vrai-aix/">devlog sur la transposition du vrai Aix dans Sextia</a>, parcourez la <a href="/below-zero/carte-sextia/">carte commentée de Sextia sous Aix</a>, ou plongez dans <a href="/below-zero/">Below Zero, notre jeu vidéo de science-fiction</a>.</p>
</section>
</div>
'''
team_ld = {"@type": "AboutPage", "@id": BASE + "/studio/#about", "url": BASE + "/studio/", "mainEntity": {"@id": ORG}}
PAGES.append(dict(path="/studio/", pagetype="AboutPage", title="Studio Flexarion : jeu vidéo indépendant à Aix-en-Provence",
  desc="Flexarion, studio de jeu vidéo indépendant à Aix-en-Provence depuis 2022 : son histoire, son équipe de huit personnes et sa science-fiction.",
  body=studio, crumbs=[("/studio/", "Le studio")], image="/assets/img/below-zero-key-art-1280.webp"))

# ---------------- BELOW ZERO ----------------
game_faq = [
 ("Quelle est l'histoire de Below Zero ?", "En 2156, une deuxième ville est découverte sous Aix-en-Provence. Identique à celle de la surface, elle semble appartenir à l'année 2306. Le joueur incarne Sacha Morel, un jeune technicien que les habitants de cette ville du futur connaissent déjà, et doit comprendre le lien entre les deux villes."),
 ("Below Zero est-il un jeu de combat ?", "Non. Below Zero est un jeu d'aventure narratif sans combat, fondé sur l'exploration de deux époques et des énigmes de causalité : chaque action dans le présent peut modifier le futur."),
 ("Sur quelles plateformes sortira Below Zero ?", "Below Zero est développé en priorité pour PC. Les versions consoles sont à l'étude. Aucune date de sortie n'est annoncée."),
 ("Below Zero a-t-il plusieurs fins ?", "Oui. Les actions dites « pivots » modifient durablement la ville de 2306 et orientent l'histoire vers plusieurs fins différentes."),
 ("Qui développe Below Zero ?", "Below Zero est développé par Flexarion, un studio indépendant basé à Aix-en-Provence et fondé en 2022."),
 ("Below Zero est-il un jeu vidéo de voyage dans le temps ?", "En un sens, oui, mais sans machine : la ville de 2306 existe sous Aix-en-Provence dès 2156. En descendant sous la surface, Sacha Morel passe d'une époque à l'autre, et ses actions dans le présent modifient le futur. Le jeu repose sur la causalité temporelle plutôt que sur les paradoxes."),
 ("Pourquoi Below Zero se passe-t-il à Aix-en-Provence ?", "Parce que la ville est née de sources d'eau chaude, sous le nom d'Aquae Sextiae, et que ses fontaines et ses places se prêtent à une science-fiction à hauteur humaine. Le studio Flexarion y est installé, et la <a href=\"/below-zero/carte-sextia/\">carte de Sextia</a> montre comment six lieux réels de la ville deviennent la cité futuriste de 2306."),
]
gfh, gfld = faq_block(game_faq, "Below Zero en questions")
bz = f'''
<div class="wrap">
<p class="kicker">Le jeu phare de Flexarion</p>
<h1>Below Zero : un jeu vidéo de science-fiction sous Aix-en-Provence</h1>
<figure class="gameplay">
<picture>
<source media="(max-width: 47.99rem)" srcset="/assets/img/below-zero-gameplay-sextia-mobile.webp 540w" sizes="100vw" width="540" height="608">
{pic("below-zero-gameplay-sextia", "Capture de jeu de Below Zero : vue à la troisième personne de Sacha, technicien à la lampe frontale et au Diapason, sur la grande place de Sextia en 2306, près d'une fontaine thermale, sous le regard d'habitants aux marques cyan", lcp=True)}
</picture>
<figcaption>Aperçu de jeu : Sacha explore Sextia en 2306, à la recherche d'objets qui résonnent entre les époques (visuel de travail).</figcaption>
</figure>
<div class="prose">
<p class="lead">La ville d'en dessous vous attendait. Below Zero est le premier jeu vidéo de Flexarion : une aventure narrative de science-fiction où l'on explore deux versions d'Aix-en-Provence, séparées par cent cinquante ans et quelques dizaines de mètres de roche. Ici, il n'y a pas d'ennemis à abattre. Seulement une question : pourquoi le futur vous connaît-il déjà ?</p>
</div>
<div class="facts"><dl>
<dt>Genre</dt><dd>Aventure narrative de science-fiction, énigmes</dd>
<dt>Studio</dt><dd>Flexarion (Aix-en-Provence)</dd>
<dt>Mode</dt><dd>Solo</dd>
<dt>Plateforme</dt><dd>PC (consoles à l'étude)</dd>
<dt>Statut</dt><dd>En développement, sortie non annoncée</dd>
<dt>Langue</dt><dd>Français</dd>
</dl></div>
<section class="prose" aria-labelledby="univers">
<h2 id="univers">L'univers : Aix-en-Provence en 2156, une ville futuriste en 2306</h2>
<p>Nous sommes en 2156. Sous le centre historique d'Aix-en-Provence, des travaux de maintenance sur le réseau des eaux thermales révèlent une cavité immense. À l'intérieur, une ville entière. Mêmes rues, mêmes places, mêmes fontaines que la surface. Mais tout y est différent : les bâtiments sont faits de verre minéral, les platanes sont devenus des colonnes végétales, et les calendriers affichent l'année 2306.</p>
<p>Ses habitants l'appellent <a href="#origine-sextia">Sextia</a>. Ils vivent là, paisiblement, sous un ciel artificiel bleu glacier. Et lorsque Sacha Morel, jeune technicien des réseaux souterrains, y pose le pied pour la première fois, ils le saluent par son prénom.</p>
<blockquote>« Te revoilà, Sacha. Tu as encore oublié la vanne, n'est-ce pas ? »</blockquote>
<p>Sacha n'a jamais vu ces gens. Pourtant, ils se souviennent de lui, de ses gestes, de ses erreurs. En faisant la navette entre les deux villes, il découvre qu'elles sont liées : ce qu'il fait à la surface en 2156 change ce qu'il trouve sous terre en 2306. Résoudre ce mystère, c'est comprendre la vérité sur cette étrange connexion, et sur lui-même.</p>
</section>
<section class="origin prose" id="origine-sextia" aria-labelledby="titre-sextia">
<h2 id="titre-sextia">D'où vient le nom « Sextia » ?</h2>
<p>Le nom de la ville souterraine n'a pas été choisi au hasard : il renvoie à la naissance même d'Aix-en-Provence.</p>
<ul>
<li><strong>122 av. J.-C.</strong> : le consul romain Caius Sextius Calvinus fonde un poste militaire près de sources d'eau chaude, après sa victoire sur les Salyens, peuple celto-ligure dont l'oppidum d'Entremont dominait la plaine.</li>
<li><strong>Aquae Sextiae</strong> : la ville prend le nom latin d'Aquae Sextiae, « les eaux de Sextius ». Le mot <em>Aquae</em> a donné, au fil des siècles, le nom actuel d'« Aix ».</li>
<li><strong>Les sources thermales</strong> : ces eaux chaudes coulent toujours sous la ville ; les thermes Sextius, établissement thermal moderne bâti près des vestiges romains, en portent encore le nom.</li>
</ul>
<p>Dans Below Zero, les habitants de 2306 ont repris la seconde moitié de ce nom antique. La cavité qui abrite leur ville est creusée autour de ces mêmes sources : là où Rome avait trouvé de l'eau chaude, le futur a bâti une ville entière. Appeler leur cité « Sextia », c'est revendiquer une filiation directe avec la fondation d'Aix… et suggérer que les deux villes partagent bien plus qu'une histoire.</p>
<p>Pour situer les lieux d'Aix-en-Provence qui ont inspiré la ville futuriste, du pavillon Vendôme à la Rotonde, ouvrez notre <a href="/below-zero/carte-sextia/">carte commentée de Sextia sous Aix</a>.</p>
</section>
<section class="prose" aria-labelledby="genre">
<h2 id="genre">Quel genre de jeu vidéo est Below Zero ?</h2>
<p>Below Zero est un <strong>jeu vidéo de science-fiction narratif</strong>, jouable en solo sur PC. Il ne ressemble ni à un jeu de tir futuriste ni à un space opera : c'est une aventure d'exploration et d'énigmes, sans combat, où la tension vient du mystère et des conséquences de vos choix.</p>
<ul>
<li><strong>Une ville futuriste souterraine :</strong> Sextia, une cité de l'an 2306 bâtie sous Aix-en-Provence, avec son ciel artificiel, ses colonnes végétales et son eau thermale éclairée de cyan.</li>
<li><strong>Un voyage dans le temps sans machine :</strong> descendre sous la ville, c'est passer de 2156 à 2306. Les deux époques coexistent, séparées par quelques dizaines de mètres de roche et cent cinquante ans.</li>
<li><strong>Une causalité temporelle jouable :</strong> réparer une vanne ou déplacer un objet dans le présent modifie ce que vous trouvez dans le futur. Le jeu repose sur ce lien de cause à effet, pas sur les paradoxes.</li>
<li><strong>Une science-fiction ancrée à Aix-en-Provence :</strong> le cours Mirabeau, la Rotonde ou les thermes de Sextius existent vraiment ; notre <a href="/below-zero/carte-sextia/">carte de Sextia, la ville futuriste sous Aix</a> montre ce que deviennent six de ces lieux au fil des siècles.</li>
</ul>
<p>Si vous aimez les jeux vidéo d'enquête, les récits d'anticipation et les villes qui cachent leur histoire, Below Zero a été pensé pour vous. Les coulisses de sa conception sont racontées dans les <a href="/devlogs/">devlogs du studio Flexarion</a>.</p>
</section>
<section aria-labelledby="mecaniques">
<h2 id="mecaniques">Les mécaniques de jeu : deux époques et une causalité temporelle</h2>
<div class="grid">
<div class="card"><h3>Exploration de deux époques</h3><p>Parcourez l'Aix de 2156 et <a href="#origine-sextia">Sextia</a> en 2306, deux villes bâties sur le même plan. Ce que vous apprenez à la surface vous aide à vous orienter sous terre.</p></div>
<div class="card"><h3>Causalité temporelle</h3><p>Réparer, déplacer, donner, laisser faire : vos actions dans le présent transforment la ville du futur. Le Diapason de Sacha vibre près des objets qui « résonnent » entre les époques.</p></div>
<div class="card"><h3>Mémoire des habitants</h3><p>Les habitants de 2306 se souviennent de choses que vous n'avez pas encore faites. Leurs souvenirs sont des indices… ou des pièges.</p></div>
<div class="card"><h3>Carnet de causalité</h3><p>Notez les liens découverts entre les deux villes, testez vos hypothèses et remontez chaque conséquence jusqu'à sa cause.</p></div>
</div>
<div class="prose">
<p>Toutes les énigmes suivent une même boucle : <strong>observer</strong> le futur, <strong>supposer</strong> un lien, <strong>agir</strong> dans le présent, puis <strong>vérifier</strong> la conséquence. Aucune erreur ne bloque la partie : elle rend seulement le chemin plus long, plus étrange ou plus triste. Les actions les plus importantes, dites « pivots », mènent à plusieurs fins. Notre game designer détaille ce système dans le <a href="/devlogs/enigmes-causalite-temporelle/">devlog sur les énigmes de causalité temporelle</a>, et notre développeur gameplay revient sur le <a href="/devlogs/accessibilite-rythme-jeu-sans-combat/">rythme et l'accessibilité sans combat</a>.</p>
</div>
</section>
<section aria-labelledby="visuels">
<h2 id="visuels">Visuels et concept arts de la ville futuriste</h2>
<p class="prose">Premières images de recherche de Below Zero. Ces visuels de travail évolueront encore avant la version finale du jeu.</p>
<div class="grid">
<figure>{pic("below-zero-capture-causalite", "Capture de travail de Below Zero : la même fontaine dans l'Aix de 2156 et dans Sextia en 2306, reliées par un fil lumineux", sizes="(max-width: 40rem) 92vw, 24rem")}<figcaption>Une même fontaine, deux époques, un fil de causalité.</figcaption></figure>
<figure>{pic("below-zero-concept-place-2306", "Concept art de la grande place souterraine de Sextia en 2306, sous un ciel artificiel bleu glacier", sizes="(max-width: 40rem) 92vw, 24rem")}<figcaption>La grande place de <a href="#origine-sextia">Sextia</a> et son ciel artificiel.</figcaption></figure>
<figure>{pic("below-zero-habitants-2306", "Concept art de trois habitants de Sextia en 2306 qui reconnaissent le héros de Below Zero", sizes="(max-width: 40rem) 92vw, 24rem")}<figcaption>Mémé Lune, Iléa et Aurèle, habitants de 2306.</figcaption></figure>
<figure>{pic("flexarion-hero-deux-villes-aix", "Vue en coupe d'Aix-en-Provence et de sa ville jumelle souterraine de 2306 dans Below Zero", sizes="(max-width: 40rem) 92vw, 24rem")}<figcaption>Aix en surface, <a href="#origine-sextia">Sextia</a> en dessous.</figcaption></figure>
</div>
</section>
<section class="prose" aria-labelledby="coulisses">
<h2 id="coulisses">Dans les coulisses du développement</h2>
<ul>
<li><a href="/devlogs/concevoir-deux-villes-aix-2156-2306/">Comment nous concevons deux villes jumelles à partir d'un seul plan</a></li>
<li><a href="/devlogs/enigmes-causalite-temporelle/">Comment une action dans le présent modifie le futur</a></li>
<li><a href="/devlogs/sound-design-ville-souterraine/">Comment sonne une ville creusée autour de sources chaudes</a></li>
<li><a href="/devlogs/character-design-habitants-futur/">Comment dessiner des personnages qui vous connaissent déjà</a></li>
<li><a href="/devlogs/concevoir-sextia-vrai-aix/">Comment Sextia transpose le vrai Aix-en-Provence (cours Mirabeau, Rotonde, thermes)</a></li>
<li><a href="/devlogs/accessibilite-rythme-jeu-sans-combat/">Comment Below Zero tient son rythme et son accessibilité sans combat</a></li>
<li><a href="/devlogs/creer-studio-jeu-video-aix/">Comment est né Flexarion, studio de jeu vidéo indépendant à Aix-en-Provence</a></li>
<li><a href="/devlogs/moteur-synchronisation-deux-villes/">Comment le moteur synchronise l'Aix de 2156 et Sextia en 2306 sans écran de chargement</a></li>
<li><a href="/devlogs/bilan-devlogs-suite-flexarion/">Le bilan de neuf devlogs et la suite du studio Flexarion</a></li>
</ul>
</section>
{gfh}
</div>
'''
vg = {"@type": "VideoGame", "@id": GAME, "name": "Below Zero", "url": BASE + "/below-zero/",
  "description": "Jeu vidéo d'aventure narrative de science-fiction, sans combat, en développement sur PC : en 2156, une ville identique à Aix-en-Provence mais datant de 2306 est découverte sous la surface. Le joueur incarne un jeune technicien que les habitants du futur connaissent déjà ; chaque action dans le présent modifie le futur.",
  "image": [BASE + "/assets/img/below-zero-gameplay-sextia-1280.webp", BASE + "/assets/img/below-zero-key-art-1280.webp", BASE + "/assets/img/below-zero-capture-causalite-1280.webp", BASE + "/assets/img/below-zero-concept-place-2306-1280.webp"],
  "genre": ["Science-fiction", "Aventure narrative", "Énigmes", "Voyage dans le temps"], "gamePlatform": "PC", "applicationCategory": "Game", "temporalCoverage": "2156/2306",
  "playMode": "SinglePlayer", "inLanguage": "fr", "creativeWorkStatus": "En développement",
  "author": {"@id": ORG}, "publisher": {"@id": ORG}, "creator": {"@id": ORG},
  "gameLocation": [{"@type": "Place", "name": "Aix-en-Provence (2156)"}, {"@type": "Place", "name": "Sextia, ville souterraine (2306)"}],
  "character": [{"@type": "Person", "name": "Sacha Morel", "description": "Jeune technicien des réseaux souterrains, personnage joueur"}],
  "keywords": "Below Zero, Flexarion, jeu vidéo de science-fiction, jeu narratif, ville futuriste, ville souterraine, Aix-en-Provence, 2156, 2306, causalité temporelle"}
PAGES.append(dict(path="/below-zero/", title="Below Zero, jeu vidéo SF à Aix-en-Provence | Flexarion",
  desc="Below Zero, jeu vidéo SF de Flexarion : en 2156, une ville futuriste de 2306 est découverte sous Aix-en-Provence. Univers, énigmes, FAQ.",
  body=bz, jsonld=[vg, gfld], crumbs=[("/below-zero/", "Below Zero")], image="/assets/img/below-zero-key-art-1280.webp",
  imgalt="Key art de Below Zero, jeu du studio Flexarion"))

# ---------------- DEVLOGS INDEX ----------------
dv = f'''
<div class="wrap">
<p class="kicker">Journal de développement</p>
<h1>Les devlogs de Flexarion : dans les coulisses de Below Zero</h1>
<div class="prose">
<p class="lead">Chaque devlog de Flexarion ouvre une porte sur la fabrication de Below Zero. Histoire du studio, level design, game design, son, personnages, moteur : l'équipe raconte ses choix, ses doutes et ses erreurs, métier par métier.</p>
</div>
<h2>Tous les articles</h2>
{article_cards(ARTICLES)}
<p class="prose">Envie de commencer par le jeu lui-même ? La <a href="/below-zero/">page de Below Zero</a> résume l'univers et les mécaniques. Vous pouvez aussi suivre les devlogs grâce au <a href="/devlogs/feed.xml">flux RSS</a>.</p>
</div>
'''
blog = {"@type": "Blog", "@id": BASE + "/devlogs/#blog", "name": "Devlogs Flexarion", "url": BASE + "/devlogs/", "inLanguage": "fr-FR",
  "publisher": {"@id": ORG}, "about": {"@id": GAME},
  "blogPost": [{"@id": BASE + aurl(a) + "#article"} for a in ARTICLES]}
PAGES.append(dict(path="/devlogs/", pagetype="CollectionPage", title="Devlogs Flexarion : journal de développement de Below Zero",
  desc="Les devlogs de Flexarion : studio de jeu vidéo à Aix, Sextia inspirée du vrai Aix, jeu sans combat, énigmes, son, personnages, moteur.",
  body=dv, jsonld=[blog], crumbs=[("/devlogs/", "Devlogs")], image="/assets/img/devlog-deux-villes-1280.webp"))

# ---------------- CONTACT ----------------
ct = f'''
<div class="wrap">
<p class="kicker">Contact &amp; presse</p>
<h1>Contacter Flexarion : presse, partenaires et joueurs</h1>
<div class="prose">
<p class="lead">Une question sur Flexarion ou sur Below Zero, une demande d'interview, une envie de tester le jeu ? Voici comment joindre le studio et où trouver notre kit presse.</p>
<h2 id="ecrire">Nous écrire</h2>
<p>Adresse e-mail du studio : <a id="email" href="/contact/#email" data-u="flexarion.officiel" data-d="gmail.com">flexarion.officiel [arobase] gmail [point] com</a></p>
<p>Localisation : Aix-en-Provence (13100), Bouches-du-Rhône, Provence-Alpes-Côte d'Azur, France. Le studio ne reçoit pas de public.</p>
<h2 id="presse">Kit presse</h2>
<h3>Flexarion en quelques lignes</h3>
<blockquote>Flexarion est un studio indépendant de jeux vidéo de science-fiction fondé en 2022 à Aix-en-Provence. Ses huit membres créent des expériences narratives immersives où les décisions du joueur influencent directement l'univers du jeu. Son premier titre, Below Zero, se déroule dans deux versions d'Aix-en-Provence séparées par cent cinquante ans.</blockquote>
<h3>Fiche d'identité</h3>
</div>
<div class="facts"><dl>
<dt>Nom</dt><dd>Flexarion</dd>
<dt>Fondation</dt><dd>2022, Aix-en-Provence</dd>
<dt>Équipe</dt><dd>8 personnes</dd>
<dt>Spécialité</dt><dd>Jeux vidéo de science-fiction narratifs</dd>
<dt>Jeu</dt><dd>Below Zero, aventure narrative (PC, en développement)</dd>
<dt>Contact presse</dt><dd>Raphaël Costa, responsable communication</dd>
</dl></div>
<div class="prose">
<h3>Visuels disponibles</h3>
<p>Les visuels ci-dessous peuvent être repris pour illustrer un article sur Flexarion ou Below Zero, avec la mention « © Flexarion ».</p>
<ul>
<li><a href="/assets/img/flexarion-logo-512.webp">Logo Flexarion (512 × 512, WebP)</a> · <a href="/favicon.svg">version vectorielle (SVG)</a></li>
<li><a href="/assets/img/below-zero-key-art-1280.webp">Key art de Below Zero (1280 × 720)</a></li>
<li><a href="/assets/img/flexarion-hero-deux-villes-aix-1280.webp">Les deux villes, vue en coupe (1280 × 720)</a></li>
<li><a href="/assets/img/below-zero-gameplay-sextia-1280.webp">Aperçu de jeu : Sacha dans Sextia (1280 × 720)</a></li>
<li><a href="/assets/img/below-zero-capture-causalite-1280.webp">Capture de travail : la fontaine des deux époques (1280 × 720)</a></li>
<li><a href="/assets/img/below-zero-concept-place-2306-1280.webp">Concept art : la grande place de Sextia (1280 × 720)</a></li>
<li><a href="/assets/img/below-zero-habitants-2306-1280.webp">Concept art : habitants de 2306 (1280 × 720)</a></li>
<li><a href="/assets/img/devlog-sextia-aix-1280.webp">Vue en coupe : vrai Aix-en-Provence et Sextia en 2306 (1280 × 720)</a></li>
<li><a href="/assets/img/devlog-accessibilite-rythme-1280.webp">Illustration : Sacha Morel et le Diapason à Sextia (1280 × 720)</a></li>
</ul>
<h2 id="suivre">Suivre le studio sur les réseaux</h2>
<p>Retrouvez Flexarion sur ses réseaux sociaux et plateformes officielles :</p>
{social_rows()}
<p>Pour les coulisses du jeu, lisez nos <a href="/devlogs/">devlogs</a>.</p>
</div>
</div>
'''
cp = {"@type": "ContactPoint", "contactType": "presse", "email": "contact@flexarion-officiel.github.io", "availableLanguage": "fr", "areaServed": "FR"}
PAGES.append(dict(path="/contact/", pagetype="ContactPage", title="Contact et kit presse du studio Flexarion",
  desc="Contacter le studio Flexarion à Aix-en-Provence et télécharger le kit presse de Below Zero : présentation, fiche d'identité, logo et visuels.",
  body=ct, crumbs=[("/contact/", "Contact & presse")], ))

# ---------------- MENTIONS ----------------
ML_MAJ, ML_MAJ_FR = "2026-11-24", "24 novembre 2026"  # à mettre à jour à chaque modification des mentions
ml = f'''
<div class="wrap prose">
<h1>Mentions légales du site Flexarion</h1>
<p class="meta">Dernière mise à jour : <time datetime="{ML_MAJ}">{ML_MAJ_FR}</time></p>
<p class="lead">Flexarion est un projet fictif. Ce site a été créé dans le cadre d'un concours de référencement entre groupes d'étudiants du BUT Informatique de l'IUT d'Aix-Marseille.</p>
<h2>Nature fictive du projet</h2>
<ul>
<li>Le studio Flexarion, le jeu Below Zero, leurs personnages et leur histoire sont <strong>entièrement fictifs</strong>.</li>
<li><strong>L'équipe de développement présentée sur ce site n'existe pas</strong> : les noms et les rôles des huit membres sont inventés. Toute ressemblance avec des personnes réelles serait fortuite.</li>
<li>Ce site est un <strong>projet pédagogique</strong> réalisé dans le cadre du module « Plan de communication et webmarketing à l'ère de l'IA » du BUT Informatique, 2e année, de l'IUT d'Aix-Marseille (département Informatique). Il participe à un concours SEO entre groupes d'étudiants autour du mot-clé « Flexarion ».</li>
<li>Aucun produit n'est vendu et aucun service n'est proposé. L'adresse e-mail de contact est gérée par les étudiants éditeurs.</li>
</ul>
<h2>Éditeurs du site</h2>
<p>Ce site est édité, à titre non commercial, par les étudiants suivants, véritables créateurs du projet :</p>
<ul>
<li>BARTAL Manal</li>
<li>CHAIB EDDOUR Kawthar</li>
<li>PETIT Noé</li>
<li>SBEGHEN Alexandre</li>
</ul>
<p>Directeurs de la publication : les étudiants listés ci-dessus. Établissement de rattachement : IUT d'Aix-Marseille, Aix-Marseille Université.</p>
<h2>Hébergement</h2>
<p>Le site est hébergé par GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis (<a href="https://pages.github.com/">pages.github.com</a>). Le code source est publié sur l'organisation GitHub <a href="https://github.com/flexarion-officiel">flexarion-officiel</a>.</p>
<h2>Usage de l'intelligence artificielle</h2>
<p>Conformément aux consignes du projet, l'usage de l'IA est documenté :</p>
<ul>
<li>Les <strong>visuels</strong> du site (logo, illustrations, concept arts, aperçus de jeu, avatars de l'équipe) ont été <strong>générés par intelligence artificielle</strong> et pourront être retravaillés par les étudiants.</li>
<li>Les textes et le code du site ont été produits avec l'assistance d'un agent IA, à partir de l'identité de marque définie par les étudiants.</li>
<li>Le détail des outils et des consignes utilisés est tenu dans le journal d'usage de l'IA du projet (fichier <code>docs/RAPPORT.md</code> du dépôt).</li>
</ul>
<h2>Crédits des icônes</h2>
<p>Les icônes des réseaux sociaux GitHub, itch.io, X et Instagram proviennent de <a href="https://simpleicons.org/">Simple Icons</a>, distribuées sous licence CC0 1.0 (domaine public). Elles sont affichées sans modification de forme, en version monochrome. L'icône LinkedIn, absente de Simple Icons, est un pictogramme monochrome simplifié dessiné pour ce site. Les noms et logos de ces services sont des marques appartenant à leurs propriétaires respectifs et ne sont utilisés que pour renvoyer vers les comptes officiels de Flexarion.</p>
<h2>Typographie</h2>
<p>Le site utilise la police <a href="https://github.com/googlefonts/Exo-2.0">Exo 2</a> (Copyright 2013 The Exo 2 Project Authors), distribuée sous licence <a href="https://openfontlicense.org/">SIL Open Font License 1.1</a>. Elle est hébergée directement sur ce site, sous forme de sous-ensembles WOFF2 (texte de la licence : <a href="/assets/fonts/OFL.txt">OFL.txt</a>) ; aucune requête n'est envoyée à un service de polices tiers.</p>
<h2>Données personnelles et cookies</h2>
<p>Ce site ne dépose aucun cookie, n'utilise aucun outil de mesure d'audience ni de publicité, et ne collecte aucune donnée personnelle via un formulaire. L'hébergeur GitHub peut enregistrer des journaux techniques (adresse IP notamment) pour des raisons de sécurité, selon sa propre politique de confidentialité.</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes et visuels de ce site sont réalisés pour un usage pédagogique. Ils ne peuvent pas être réutilisés à des fins commerciales sans l'accord des étudiants éditeurs. Les noms de lieux réels (Aix-en-Provence, cours Mirabeau, Sainte-Victoire…) ne sont utilisés que comme cadre de fiction.</p>
<h2>Liens</h2>
<p>Conformément au règlement du concours, ce site ne contient aucun lien vers les sites des autres groupes participants.</p>
<p><a href="/">Retour à l'accueil de Flexarion</a></p>
<h2>Droit applicable</h2>
<p>Les présentes mentions légales sont régies par le droit français. En cas de litige relatif au site ou à son contenu, et à défaut de résolution amiable, les tribunaux français compétents seront seuls compétents.</p>
</div>
'''
PAGES.append(dict(path="/mentions-legales/", title="Mentions légales | Flexarion",
  desc="Mentions légales de Flexarion : projet pédagogique de l'IUT d'Aix-Marseille, étudiants éditeurs, hébergement, usage de l'IA et droit applicable.", robots="noindex, follow",
  body=ml, crumbs=[("/mentions-legales/", "Mentions légales")]))

# ---------------- 404 ----------------
nf = '''
<div class="wrap prose">
<p class="kicker">Erreur 404</p>
<h1>Cette page n'existe pas… ou pas encore</h1>
<p class="lead">Peut-être existera-t-elle en 2306. En attendant, voici quelques chemins sûrs pour remonter à la surface de Flexarion.</p>
<ul>
<li><a href="/">Accueil du studio Flexarion</a></li>
<li><a href="/below-zero/">Découvrir Below Zero</a></li>
<li><a href="/devlogs/">Lire les devlogs</a></li>
<li><a href="/contact/">Contact &amp; presse</a></li>
</ul>
</div>
'''
PAGES.append(dict(path="/404.html", title="Page introuvable | Flexarion", desc="Cette page du site Flexarion est introuvable. Retrouvez le studio, le jeu Below Zero et les devlogs depuis l'accueil.",
  body=nf, robots="noindex, follow", nocanon=True))

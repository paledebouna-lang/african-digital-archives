from .core import (Page, add, section, intro, cols, card, feature, ul, img, media_text, cta_band, btn, buttons,
                   faq, page_hero, notice, steps, table, chips, stat)
from .icons import icon

# État réel de chaque module dans la version livrée d'ARCHIVA360 (tenu à jour avec le dépôt du produit, docs/conformite.md).
# ok : disponible ; part : disponible en partie (la description dit ce qui manque) ; plan : prévu, pas encore livré.
MODULES = [
    ("Tableau de bord", "Par profil : tâches à traiter, documents à signer, courrier, échéances, indicateurs et rapports.", "ok"),
    ("Documents", "Le cœur de la GED : enregistrer, classer, versionner, réserver, relier, traiter en lot, avec une référence attribuée automatiquement.", "ok"),
    ("Dossiers", "Plan de classement avec droits par dossier, dossiers d'affaire regroupés automatiquement, vues dynamiques.", "ok"),
    ("Numérisation et capture", "Casiers de capture, dépôt en lot, dossiers surveillés, messagerie, séparation par intercalaires à code, photo depuis le téléphone. Les scans sortent en PDF/A-2b, validé par l'outil de référence veraPDF.", "ok"),
    ("Contrôle qualité de la numérisation", "Échantillon tiré au hasard et reproductible, examen pièce par pièce, défauts nommés, lot accepté ou refusé selon un seuil, fiche de contrôle en PDF, attestation de numérisation.", "ok"),
    ("Inventaire des fonds", "Avant de scanner : chaque fonds décrit (mètres linéaires, boîtes, état, sensibilité), classé par priorité, et décidé : numériser, garder sur papier, éliminer ou verser. Import depuis un tableur, état des lieux en PDF.", "ok"),
    ("Tableau de bord du programme", "Avancement de la numérisation, pages par mois, contrôles qualité, rayonnages à libérer, temps pour retrouver un document avant et après. Plan de classement commun exportable d'une organisation à l'autre.", "ok"),
    ("OCR et extraction", "Lecture du texte en français, en anglais et en arabe ; reconnaissance du type de document et extraction de champs par des règles que vous paramétrez.", "ok"),
    ("Recherche", "Plein texte et métadonnées, opérateurs ET, OU, SAUF, recherche avancée, recherches enregistrées, question posée avec vos mots.", "ok"),
    ("Assistant documentaire", "Phrases clés d'un document, doublons, classement proposé, valeurs repérées dans le texte. Pas d'assistant conversationnel ni de comparaison de documents ; le résumé rédigé par un modèle de langage est une option, fermée par défaut.", "part"),
    ("Circuits de validation", "Concepteur graphique de circuits, délais, relances, délégations, transfert de tâche, suivi.", "ok"),
    ("Courrier", "Courrier arrivé, départ et interne : enregistrement, imputation, traitement, réponse, registres, fiche d'imputation imprimable à QR code.", "ok"),
    ("Notes de service", "Diffusion d'une note aux services et aux personnes, accusé de prise de connaissance, taux de lecture, relance des retardataires. La confidentialité du document est toujours respectée.", "ok"),
    ("Parapheur et signature", "Parapheur, visa et signature simple avec spécimen ou tracé, signature en lot, code de vérification. La signature par certificat, avec un prestataire de confiance, n'est pas encore livrée.", "part"),
    ("Chiffrement et coffre-fort", "Tous les fichiers sont chiffrés sur le disque (AES-256), sans changer leur empreinte d'origine. Un espace coffre-fort séparé, avec ses propres accès, reste prévu.", "part"),
    ("Records management", "Règles de conservation par type de document, point de départ, durée, sort final, gel juridique.", "ok"),
    ("Calendrier de conservation", "Échéances calculées automatiquement ; élimination sur bordereau validé par deux personnes, versement, export SEDA ; délai de communicabilité au public.", "ok"),
    ("Pérennité des formats", "Format de chaque fichier identifié par son contenu, documents à risque signalés, conversion en PDF/A en gardant l'original. Export des données ouvertes, sans jamais le fichier.", "ok"),
    ("Archives physiques", "Localisation des documents du site jusqu'à la boîte, demandes d'originaux, prêts et retours, relance des retards, déplacements, récolements par code.", "ok"),
    ("Codes et QR codes", "QR code sur les intercalaires, les fiches de signature papier, les étiquettes de boîtes et les fiches d'imputation : le téléphone ouvre directement la bonne fiche.", "ok"),
    ("Journal d'audit", "Qui, quoi, quand, depuis où. Journal chaîné, qui ne peut être ni modifié ni effacé, et dont l'intégrité se vérifie à l'écran.", "ok"),
    ("Sécurité", "Double authentification, connexion par annuaire ou connexion unique, filtrage des fichiers, état du serveur et alertes. Pas de suivi des appareils et des sessions.", "part"),
    ("Sauvegarde et restauration", "Sauvegarde quotidienne, copie hors du serveur, essai de restauration. Pas de réplication ni de plan de reprise outillé.", "part"),
    ("Modules métier et packs", "Contrats, factures, appels d'offres, instances et délibérations, scolarité, marchés publics, guichet, numérisation d'un fonds : des packs installés d'un clic, que vous pouvez exporter et importer.", "ok"),
    ("Application mobile", "S'installe depuis le navigateur sur Android et iPhone : tâches, parapheur, recherche, photo, notifications. Pas encore sur les stores.", "ok"),
    ("Portail public", "Consultation ouverte d'archives et dépôt de demandes par les usagers. Aujourd'hui : seule la vérification publique d'un document signé, par son code.", "plan"),
    ("Administration", "Instances isolées, organigramme, utilisateurs, profils et droits, paramétrage sans développement, API, SDK et serveur CMIS.", "ok"),
]
BADGE = {"ok": ("is-mvp", "Disponible"), "part": ("is-v2", "Disponible en partie"), "plan": ("is-v3", "Prévu")}


def build():
    arch = f'''<div class="archi">
<div class="archi__row">
<div class="archi__box"><h4>Capture</h4><ul><li>Dépôt en lot</li><li>OCR</li><li>E-mail</li><li>Mobile</li><li>API</li></ul></div>
<div class="archi__box"><h4>Gestion</h4><ul><li>GED</li><li>Dossiers</li><li>Circuits</li><li>Recherche</li><li>Parapheur</li><li>Courrier</li></ul></div>
<div class="archi__box"><h4>Archivage</h4><ul><li>Conservation</li><li>Cycle de vie</li><li>Élimination</li><li>Versement</li><li>Intégrité</li></ul></div></div>
<div class="archi__box is-ai"><h4>Assistant documentaire</h4><ul><li>OCR</li><li>Classement proposé</li><li>Extraction</li><li>Recherche avec vos mots</li><li>Phrases clés</li><li>Doublons</li></ul></div>
<div class="archi__box is-vault"><h4>Sécurité et preuve</h4><ul><li>Droits</li><li>Double authentification</li><li>Journal d'audit</li><li>Empreintes</li><li>Sauvegarde</li><li>Restauration</li></ul></div></div>'''

    features = [
        ("archiva360-validation-capture.webp", "Capture", "Le papier devient une information exploitable", "Déposez, importez ou photographiez. ARCHIVA360 lit le texte, reconnaît le type de document d'après vos règles, extrait les champs que vous avez définis et propose un classement. Vous validez.", ["OCR en français, en anglais et en arabe", "Extraction par règles : dates, montants, numéros", "Séparation des lots par intercalaires à code", "Capture par dépôt, dossier surveillé, e-mail, téléphone et API"], "solutions/capture-numerisation/"),
        ("archiva360-recherche.webp", "Recherche", "Retrouver un document sans connaître son classement", "« Factures de plus de 5 millions reçues en mars 2026 » : la phrase devient des critères de recherche, que la page vous montre. La recherche ne porte que sur ce que vous avez le droit de voir.", ["Plein texte et métadonnées", "Filtres par type, dossier, période, montant, état", "Recherches enregistrées et historique", "Opérateurs ET, OU, SAUF"], "solutions/ged/"),
        ("archiva360-situation-archives.webp", "Archivage", "Chaque document a une durée de vie maîtrisée", "Les règles de conservation définies avec votre archiviste s'appliquent automatiquement. Le calendrier affiche les échéances ; les décisions restent humaines et tracées.", ["Règles de conservation par type de document", "Échéances calculées automatiquement", "Gel juridique", "Élimination validée par deux personnes, empreinte SHA-256"], "solutions/sae/"),
        ("archiva360-programme.webp", "Programme de numérisation", "Du fonds papier inventorié au document retrouvé en quelques secondes", "Recensez les fonds avant de scanner et décidez de leur sort. Pendant la campagne, chaque lot est contrôlé par échantillon et les scans sortent en PDF/A. Le tableau de bord montre où en est le programme, pour vous et pour votre tutelle.", ["Inventaire des fonds, priorités et décisions", "Contrôle qualité par échantillon, lot accepté ou refusé", "Scans en PDF/A-2b, validés par veraPDF", "Indicateurs : pages, avancement, rayonnages libérés, temps de recherche"], "solutions/capture-numerisation/"),
        ("archiva360-controle-integrite.webp", "Pilotage", "Savoir où vous en êtes, à tout moment", "Tableaux de bord par profil, échéances et alertes, rapports que l'administrateur conçoit lui-même. L'état du serveur signale un service arrêté, un disque presque plein ou une sauvegarde trop ancienne.", ["Tableaux de bord et rapports paramétrables", "Alertes d'échéance et récapitulatif périodique", "État du serveur et anomalies par e-mail", "Journal d'audit vérifiable"], "solutions/securite/"),
    ]
    feat_html = ""
    for i, (shot, eb, h, p, li, link) in enumerate(features):
        feat_html += media_text(img(shot, h, frame=True),
                                f'<span class="eyebrow">{eb}</span><h2>{h}</h2><p class="lead">{p}</p>{ul(li)}<a class="more-link" href="~/{link}">En savoir plus {icon("arrow-right")}</a>',
                                right=i % 2 == 1)

    editions = cols(
        card("ARCHIVA360 Cloud", "Pour les PME, associations, cabinets, petites administrations et établissements scolaires. 100 % en ligne, prêt en quelques jours.", "cloud",
             extra=ul(["Abonnement mensuel", "Mises à jour incluses", "Hébergement et sauvegardes gérés par ADA"])),
        card("ARCHIVA360 Enterprise", "Pour les banques, assurances, grands groupes, industries et universités.", "briefcase",
             extra=ul(["API, SDK et serveur CMIS", "Annuaire LDAP et connexion unique (OpenID Connect)", "Circuits complexes", "Installation dans votre infrastructure"])),
        card("ARCHIVA360 Government", "Pour les ministères, mairies, collectivités, établissements publics et agences.", "landmark",
             extra=ul(["Installation sur site ou hébergement privé", "Double authentification, journal d'audit vérifiable", "Conservation, élimination, export SEDA", "Packs : instances et délibérations, marchés publics, guichet"])), n=3)

    add(Page(
        "archiva360", "ARCHIVA360 — la plateforme",
        seo_title="ARCHIVA360 : plateforme de gestion documentaire et d'archivage | ADA",
        description="ARCHIVA360 réunit GED, archivage électronique, records management, archives physiques, IA documentaire et préservation dans une seule plateforme, en SaaS ou sur site.",
        hero=page_hero("ARCHIVA360, la plateforme documentaire pensée pour l'Afrique",
                       "Capturer, gérer, archiver et préserver vos documents papier et numériques dans un seul outil, en français et en anglais, dans le cloud ou dans votre propre infrastructure.",
                       [("ARCHIVA360", None)], "Plateforme",
                       buttons(btn("Essayer la démo interactive", "~/archiva360/demo-interactive/", "white"), btn("Offres et tarifs", "~/archiva360/offres-et-tarifs/", "outline")),
                       media=img("archiva360-tableau-de-bord.webp", "Tableau de bord ARCHIVA360", frame=True, lazy=False)),
        body=section(feat_html)
        + section('<div class="wp-block-columns cols-2 gap-lg is-vertically-aligned-center" style="--cols:2"><div class="wp-block-column">'
                  + intro("Une architecture, cinq briques", "Capture, gestion et archivage s'appuient sur deux couches communes : l'assistant documentaire, qui lit et propose, et la sécurité, qui protège et prouve.", "Architecture")
                  + ul(["Multi-organisations : chaque organisation dispose d'un espace strictement isolé", "Installation dédiée possible, dans votre propre infrastructure", "Interface en français et en anglais", "Packs métier : types de documents, circuits et règles prêts à installer, que vous adaptez"])
                  + f'</div><div class="wp-block-column">{arch}</div></div>', "navy")
        + section(intro("Trois éditions", "Le même cœur logiciel, trois façons de le déployer.", "Éditions", center=True) + editions
                  + buttons(btn("Comparer les offres", "~/archiva360/offres-et-tarifs/"), center=True).replace('class="wp-block-buttons', 'class="wp-block-buttons mt-l'), "mist")
        + section('<div class="wp-block-columns cols-4" style="--cols:4">'
                  + "".join(f'<div class="wp-block-column">{stat(v, l)}</div>' for v, l in [(str(len(MODULES)), "modules, dont " + str(sum(1 for m in MODULES if m[2] == "ok")) + " disponibles en entier"), ("8", "packs métier installables d'un clic"), ("3", "éditions : Cloud, Enterprise, Government"), ("2", "langues : français, anglais")])
                  + "</div>", "white", "is-compact")
        + section(media_text(img("archiva-go-mobile.webp", "Application ARCHIVA GO", 420, 860, cls="is-mobile"),
                             f'<span class="eyebrow">Mobile</span><h2>ARCHIVA GO, vos archives dans la poche</h2><p class="lead">Traiter une tâche, signer au doigt, retrouver un document ou photographier une pièce, depuis Android ou iPhone, en installant l\'application directement depuis le navigateur.</p>{ul(["Tâches : approuver, refuser, transférer", "Parapheur : signer au doigt", "Recherche et consultation", "Photo d’un document vers la capture, notifications"])}<a class="more-link" href="~/archiva360/archiva-go/">Découvrir ARCHIVA GO {icon("arrow-right")}</a>'), "mist")
        + section(cta_band("Voyez ARCHIVA360 avec vos propres documents", "Nous préparons une démonstration sur un échantillon de vos documents : vous jugez sur pièces.",
                           btn("Demander une démonstration", "~/archiva360/demo/", "white"))),
        nav="archiva360"))

    # Modules
    mods = "".join(
        f'<div class="module" id="module-{i+1:02d}"><span class="module__num">MODULE {i+1:02d}</span><h3>{t}</h3><p>{d}</p><span class="badge {BADGE[v][0]}">{BADGE[v][1]}</span></div>'
        for i, (t, d, v) in enumerate(MODULES))
    roles = [("Administrateur de plateforme", "Crée les instances et surveille le serveur. Ne voit pas le contenu des instances."), ("Administrateur fonctionnel", "Paramètre son instance : types, circuits, règles, profils."),
             ("Administrateur technique", "Gère les utilisateurs, la connexion et le journal de son instance."), ("Archiviste", "Classe, capture et paramètre les documents."),
             ("Records manager", "Gère les règles de conservation, les éliminations et les versements."), ("Bureau d'ordre", "Enregistre et distribue le courrier."),
             ("Signataire", "Vise et signe au parapheur."), ("Agent", "Crée, traite et consulte selon ses droits."), ("Profils sur mesure", "Vous composez vos propres profils, action par action.")]
    meta = ["Référence", "Titre", "Type de document", "Auteur", "Date d'enregistrement", "Entité propriétaire", "Dossier de classement", "Niveau de confidentialité", "État",
            "Mots-clés", "Version", "Fichier", "Taille", "Empreinte SHA-256", "Texte lu (OCR)", "Règle de conservation", "Échéance", "Sort final", "Emplacement physique",
            "Signatures", "Champs propres au type de document"]
    add(Page(
        "archiva360/modules", "Les modules d'ARCHIVA360",
        description="Documents, capture, recherche, circuits, courrier, parapheur, conservation, modules métier, application mobile : les modules d'ARCHIVA360, avec pour chacun ce qui est disponible aujourd'hui.",
        hero=page_hero("Les modules d'ARCHIVA360", "Pour chaque module, nous disons ce qui est disponible aujourd'hui, ce qui ne l'est qu'en partie, et ce qui est prévu.",
                       [("ARCHIVA360", "archiva360/"), ("Modules", None)], "Fonctionnalités"),
        body=section(intro("Tous les modules", "« Disponible » : livré et vérifié par des essais automatiques. « Disponible en partie » : la description dit ce qui manque. « Prévu » : pas encore livré.", split=True)
                     + f'<div class="module-grid">{mods}</div>')
        + section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                  + intro("Des profils et des droits précis", "Chaque personne voit et fait uniquement ce que ses profils autorisent. Les profils se cumulent et se combinent avec des droits par dossier et par niveau de confidentialité.", "Utilisateurs")
                  + '</div><div class="wp-block-column">'
                  + table(["Profil", "Périmètre"], roles, "is-style-stripes") + "</div></div>", "mist")
        + section(intro("Les informations de chaque document", "Chaque document porte ces informations. Vous y ajoutez les champs propres à chaque type de document, sans développement.", "Données")
                  + chips(meta) + notice("Chaque fichier reçoit une empreinte SHA-256 à son dépôt. Si le fichier est modifié, son empreinte ne correspond plus à celle d'origine : le contrôle d'intégrité le signale."))
        + section('<div class="wp-block-columns cols-2 gap-lg is-vertically-aligned-center" style="--cols:2"><div class="wp-block-column">'
                  + intro("Essayez : la preuve d'intégrité", "Modifiez le texte ci-contre, même d'une seule lettre : l'empreinte change entièrement. C'est ainsi qu'ARCHIVA360 détecte toute altération d'une archive.", "Démonstration")
                  + '</div><div class="wp-block-column"><div class="hash-demo"><label for="hash-input">Contenu du document</label>'
                  + '<textarea id="hash-input" rows="3">Contrat fournisseur 2026-0045 — montant : 4 500 000 FCFA — durée : 3 ans.</textarea>'
                  + '<label class="mt-m">Empreinte SHA-256</label><code aria-live="polite">…</code><p class="hash-status is-ok"><i></i><span>Intègre.</span></p></div></div></div>', "mist")
        + section(cta_band("Quel périmètre pour commencer ?", "Nous vous aidons à choisir les modules utiles dès le départ, sans payer pour ce dont vous n'avez pas besoin.",
                           btn("Parler à un expert", "~/contact/?sujet=demo", "white"))),
        nav="archiva360"))

    # Assistant documentaire (adresse conservée : archiva360/archiva-ai)
    subs = [("Lecture du texte", "OCR en français, en anglais et en arabe. <b>Disponible.</b>", "file"),
            ("Classement proposé", "Un dossier et des mots-clés, d'après les documents voisins. <b>Disponible.</b>", "folder"),
            ("Recherche avec vos mots", "La phrase devient des critères de recherche, que la page vous montre. <b>Disponible.</b>", "search"),
            ("Valeurs repérées", "Dates, montants, e-mails et téléphones trouvés pour les champs vides. <b>Disponible.</b>", "database"),
            ("Phrases clés", "Les phrases du document qui portent le plus ses mots marquants. <b>Disponible.</b>", "files"),
            ("Doublons", "Même fichier, ou contenu presque identique. <b>Disponible.</b>", "blocks"),
            ("Résumé rédigé", "Par un modèle de langage, installé chez vous ou extérieur. <b>En option, fermée par défaut.</b>", "sparkles"),
            ("Comparaison de versions", "Ce qui a changé entre deux documents. <b>Prévu.</b>", "layers"),
            ("Assistant conversationnel", "Poser des questions sur un fonds. <b>Prévu.</b>", "workflow"),
            ("Transcription audio et vidéo", "<b>Prévu.</b>", "play")]
    examples = ul(["« Les factures de plus de 10 millions reçues en mars 2026 »", "« Les procès-verbaux de cette année sur le budget »",
                   "« Les contrats périmés de l’année dernière »", "« Les documents enregistrés depuis septembre »"], "dash")
    add(Page(
        "archiva360/archiva-ai", "L'assistant documentaire d'ARCHIVA360",
        description="L'assistant documentaire d'ARCHIVA360 lit, propose un classement, repère des valeurs et signale les doublons. Tout est calculé sur votre serveur ; il propose, vous décidez.",
        hero=page_hero("Un assistant qui propose, un archiviste qui décide", "Moins de saisie et de recherche, sans jamais perdre le contrôle de vos archives, et sans qu'aucun document ne quitte votre serveur.",
                       [("ARCHIVA360", "archiva360/"), ("Assistant documentaire", None)], "Assistance documentaire",
                       buttons(btn("Voir une démonstration", "~/archiva360/demo/", "white")),
                       media=img("archiva360-assistant.webp", "Assistant documentaire ARCHIVA360", frame=True, lazy=False)),
        body=section(intro("Ce que fait l'assistant aujourd'hui", "Six fonctions sont disponibles. Elles reposent sur des calculs faits sur le texte de vos documents, pas sur un modèle de langage : c'est ce qui permet de tout faire tourner chez vous.", "Fonctions")
                     + cols(*[card(t, d, ic) for t, d, ic in subs], n=5, cls="gap-sm")
                     + notice("Nous préférons le dire clairement : l'assistant n'est pas une intelligence artificielle générative. Il ne rédige pas, ne converse pas et ne compare pas encore des documents. Le résumé rédigé est la seule fonction qui fait appel à un modèle de langage, et elle reste fermée tant que vous ne l'ouvrez pas."))
        + section(media_text(img("archiva360-recherche.webp", "Recherche avec vos mots", frame=True),
                             '<span class="eyebrow">Exemples</span><h2>Demandez avec vos mots</h2>' + examples
                             + "<p>La page affiche toujours ce qu'elle a compris : type de document, période, montant, mots cherchés. Ce qu'elle n'a pas compris reste cherché en plein texte.</p>"), "mist")
        + section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                  + intro("Nos garde-fous", "Une assistance utile dans l'archivage est une assistance encadrée.", "Gouvernance")
                  + '</div><div class="wp-block-column">'
                  + ul(["<strong>L'assistant propose, il ne décide pas</strong> : aucun classement, aucune valeur n'est enregistré sans que vous l'acceptiez.",
                        "<strong>Respect des droits</strong> : un document n'est comparé qu'à ceux que vous avez le droit de voir.",
                        "<strong>Rien ne sort du serveur</strong> : tout est calculé sur place, sans service extérieur.",
                        "<strong>Traçabilité</strong> : chaque proposition acceptée est inscrite au journal d'audit.",
                        "<strong>Résumé rédigé</strong> : il demande deux accords, et un document confidentiel n'est jamais envoyé à un service extérieur."])
                  + "</div></div>", "navy")
        + section(cta_band("Voyez l'assistant sur vos documents", "Envoyez-nous un lot d'exemple : nous vous montrons ce qu'il en tire, et ce qu'il n'en tire pas.", btn("Organiser un essai", "~/contact/?sujet=demo", "white"))),
        nav="archiva360"))

    # ARCHIVA GO
    add(Page(
        "archiva360/archiva-go", "ARCHIVA GO — l'application mobile",
        description="ARCHIVA GO, l'application mobile d'ARCHIVA360 : elle s'installe depuis le navigateur sur Android et iPhone, sans passer par un store.",
        hero=page_hero("ARCHIVA GO, l'archive dans votre poche", "L'application mobile d'ARCHIVA360 s'installe depuis le navigateur, sur Android comme sur iPhone, à l'adresse ARCHIVA360 de votre organisation : sans store, toujours à jour.",
                       [("ARCHIVA360", "archiva360/"), ("ARCHIVA GO", None)], "Application mobile",
                       buttons(btn("Demander une démonstration", "~/archiva360/demo/", "white"),
                               btn("Essayer la démo", "~/archiva360/demo-interactive/", "outline")),
                       media=img("archiva-go-mobile.webp", "Application ARCHIVA GO", 420, 860, cls="is-mobile", lazy=False)),
        body=section(intro("Installer en 30 secondes", "Ouvrez sur votre téléphone l'adresse ARCHIVA360 que votre organisation vous a donnée, connectez-vous, puis ajoutez l'application à votre écran d'accueil. Elle s'ouvre ensuite en plein écran.", "Installation")
                     + cols('<h3>Sur Android (Chrome)</h3>' + steps([
                                ("Connectez-vous", "Ouvrez l'adresse ARCHIVA360 de votre organisation dans Chrome."),
                                ("Touchez « Installer »", "Le bouton apparaît sur l'accueil. À défaut : menu ⋮, puis « Installer l'application » ou « Ajouter à l'écran d'accueil »."),
                                ("Autorisez les notifications", "Dans l'application, puis dans les réglages du téléphone pour Chrome.")]),
                            '<h3>Sur iPhone et iPad (Safari)</h3>' + steps([
                                ("Connectez-vous dans Safari", "L'installation sur iPhone passe obligatoirement par Safari."),
                                ("Touchez « Partager »", "Le carré avec une flèche vers le haut. Faites défiler le panneau jusqu'à « Sur l'écran d'accueil », puis « Ajouter »."),
                                ("Ouvrez l'application depuis son icône", "C'est seulement là que l'iPhone permet d'activer les notifications.")]), n=2, cls="gap-lg"))
        + section(intro("Ce que vous pouvez faire", "Ces fonctions ont été essayées sur un téléphone Android et sur un iPhone.", "Fonctions") + cols(*[feature(t, d, ic) for t, d, ic in [
            ("Voir ce qui vous attend", "Tâches, documents à signer, courrier à traiter, notifications. <b>Disponible.</b>", "inbox"),
            ("Traiter et transférer une tâche", "Approuver, refuser, ou confier la tâche à un collègue. <b>Disponible.</b>", "check-circle"),
            ("Signer au doigt", "Signature simple au parapheur, confirmée par votre mot de passe. <b>Disponible.</b>", "pen"),
            ("Rechercher et consulter", "La recherche d'ARCHIVA360, et l'ouverture des documents. <b>Disponible.</b>", "search"),
            ("Photographier un document", "La photo part dans un casier de capture, où son texte est lu. <b>Disponible.</b>", "scan"),
            ("Recevoir des notifications", "Sur l'écran verrouillé ; les toucher ouvre le document. <b>Disponible.</b>", "key"),
            ("Scanner un QR code", "Identifier une boîte ou un dossier physique et ouvrir sa fiche. <b>Prévu.</b>", "qr"),
            ("Travailler hors connexion", "Par choix de confidentialité, aucun document n'est gardé sur le téléphone : sans réseau, l'application affiche « hors connexion ». <b>Non disponible.</b>", "cloud"),
            ("Paramétrer", "Le paramétrage (types, circuits, règles) se fait sur ordinateur.", "users")]], n=3, cls="gap-lg"), "mist")
        + section(notice("L'application n'est pas publiée sur Google Play ni sur l'App Store. Elle s'installe depuis le navigateur et se met à jour toute seule. Un téléphone perdu ne contient aucun document : il suffit de changer le mot de passe du compte.", ""), "white", "is-compact"),
        nav="archiva360"))

    # Offres et tarifs
    plans = [
        ("Start", "Petites structures", "25 000", "FCFA / mois", False, ["5 utilisateurs", "Stockage limité", "Documents et recherche", "OCR", "Sauvegarde", "Support"]),
        ("Business", "PME", "75 000", "FCFA / mois", True, ["20 utilisateurs", "Circuits de validation", "Courrier et parapheur", "Journal d'audit", "API", "Règles de conservation", "Application mobile"]),
        ("Professional", "Organisations en croissance", "200 000", "FCFA / mois", False, ["Utilisateurs selon besoin", "Records management complet", "Localisation des archives physiques", "Modules métier et packs", "Formation incluse"]),
        ("Enterprise", "Grands groupes", "Sur devis", "", False, ["Utilisateurs illimités selon contrat", "Annuaire, connexion unique, API, CMIS", "Circuits avancés", "Installation dédiée", "Engagements de service au contrat"]),
        ("Government", "Administrations", "Sur devis", "", False, ["Infrastructure dédiée", "Sur site ou hébergement privé", "Double authentification", "Intégration au système d'information", "Packs secteur public"]),
    ]
    pt = [
        f'<div class="pricing-table{" is-featured" if f else ""}">{"<span class=pricing-table__badge>Le plus choisi</span>" if f else ""}<h3>ARCHIVA {n}</h3><p class="pricing-table__for">{w}</p>'
        f'<div class="pricing-table__price">{"<small>À partir de</small>" if u else "<small>&nbsp;</small>"}<b>{p}</b> <span>{u}</span></div>{ul(li)}'
        f'{btn("Demander un devis" if not u else "Démarrer", "~/contact/?sujet=devis", None if f else "outline", arrow=False)}</div>'
        for n, w, p, u, f, li in plans]
    pricing = ('<div class="wp-block-columns cols-3" style="--cols:3">'
               + "".join(f'<div class="wp-block-column">{x}</div>' for x in pt) + "</div>"
               + '<p class="has-small-font-size has-muted-color mt-m">Tarifs de lancement indicatifs, hors taxes. Le stockage, le nombre d’utilisateurs, les workflows et les exigences de sécurité peuvent faire varier fortement le prix.</p>')
    add(Page(
        "archiva360/offres-et-tarifs", "Offres et tarifs",
        description="ARCHIVA Start, Business, Professional, Enterprise, Government et Heritage : les offres ARCHIVA360 et les tarifs de lancement en FCFA.",
        hero=page_hero("Offres et tarifs", "Des prix pensés pour le marché africain, en FCFA. Le nombre d'utilisateurs, le volume de stockage, les workflows et les exigences de sécurité font varier le prix : chaque proposition est ajustée à votre situation.",
                       [("ARCHIVA360", "archiva360/"), ("Offres et tarifs", None)], "Tarifs"),
        body=section(pricing)
        + section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                  + card("ARCHIVA Heritage", "Pour les bibliothèques, musées, archives historiques, universités et institutions du patrimoine culturel : numérisation patrimoniale, préservation OAIS, portail public de consultation.", "library", "~/secteurs/patrimoine/", "Découvrir l'offre Heritage")
                  + '</div><div class="wp-block-column">'
                  + card("Stockage et archivage longue durée", "Facturation selon le volume (10 Go, 100 Go, 1 To, 10 To…) et abonnement annuel pour la conservation longue durée. Hébergement privé pour les grands comptes.", "hard-drive", "~/services/hebergement/", "Voir l'hébergement")
                  + "</div></div>", "mist")
        + section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                  + intro("Questions sur les tarifs", "", "FAQ") + '</div><div class="wp-block-column">'
                  + faq([("Les prix sont-ils définitifs ?", "Il s'agit d'une grille de lancement indicative. Chaque proposition commerciale est établie après un échange sur vos volumes, vos utilisateurs et vos exigences."),
                         ("La numérisation est-elle comprise ?", "Non. La numérisation est un service facturé à la page ou au projet (scan simple, scan + OCR, scan + OCR + indexation, traitements complexes). Voir le service Numérisation."),
                         ("Y a-t-il des frais d'installation ?", "Les éditions Cloud démarrent sans frais d'installation. Les projets Enterprise et Government comprennent une phase d'intégration chiffrée au devis."),
                         ("Peut-on payer annuellement ?", "Oui, l'abonnement annuel est proposé pour toutes les offres.")])
                  + "</div></div>"),
        nav="archiva360"))

    # Démo
    add(Page(
        "archiva360/demo", "Demander une démonstration d'ARCHIVA360",
        description="Demandez une démonstration d'ARCHIVA360 sur vos propres documents.",
        hero=page_hero("Demander une démonstration", "Une démonstration de 45 minutes, en visioconférence ou dans vos locaux à Abidjan, préparée avec un échantillon de vos documents.",
                       [("ARCHIVA360", "archiva360/"), ("Démonstration", None)], "Démonstration"),
        body=section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                     + intro("Comment se déroule la démonstration", "", "Déroulé")
                     + '<ol class="steps">' + "".join(f"<li><div><h3>{t}</h3><p>{d}</p></div></li>" for t, d in [
                         ("Un premier échange", "15 minutes pour comprendre vos documents et vos priorités."),
                         ("La préparation", "Vous nous confiez quelques documents anonymisés ; nous les chargeons dans un espace de démonstration."),
                         ("La démonstration", "Capture, recherche, classement, conservation et audit sur vos propres exemples."),
                         ("La proposition", "Une proposition de périmètre et de budget, sans engagement.")]) + "</ol>"
                     + '<div class="card is-flat mt-l"><h3>Pas le temps d\'attendre ?</h3><p>La démo interactive fonctionne tout de suite dans votre navigateur. C\'est une maquette qui tourne sur votre poste, avec vos propres fichiers : elle donne une idée de l\'interface, mais ce n\'est pas le produit complet.</p>' + btn("Ouvrir la démo interactive", "~/archiva360/demo-interactive/", small=True) + '</div>'
                     + '</div><div class="wp-block-column">' + _form("demo") + "</div></div>"),
        nav="archiva360"))


def _form(default):
    from .pages_main import contact_form
    return contact_form(default)

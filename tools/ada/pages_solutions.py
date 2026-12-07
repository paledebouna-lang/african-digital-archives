from .core import (Page, add, section, intro, cols, card, feature, ul, img, media_text, cta_band, btn, buttons,
                   faq, page_hero, notice, steps, table, chips, MENU)
from .icons import icon

# Chaque page dit ce que fait ARCHIVA360 aujourd'hui. Ce qui n'est pas encore livré est marqué « Prévu » ou « Pas encore »,
# dans la fonction concernée : rien n'est annoncé comme disponible sans l'être (voir docs/conformite.md du dépôt du produit).
SOLUTIONS = [
    {
        "slug": "ged", "title": "GED — Gestion électronique des documents", "short": "GED", "icon": "folder",
        "desc": "Enregistrer, classer, versionner et retrouver vos documents au quotidien, avec droits d'accès et traçabilité.",
        "hero": "Vos équipes créent, reçoivent et modifient des documents toute la journée. La GED d'ARCHIVA360 les range au bon endroit, avec les bonnes métadonnées, et les rend retrouvables sans connaître leur classement.",
        "shot": ("archiva360-fiche-document.webp", "Capture d'écran : fiche d'un document dans ARCHIVA360"),
        "features": [
            ("Dépôt et import", "Dépôt à l'écran, en lot, par dossier surveillé, par e-mail, par l'API ou depuis le téléphone.", "download"),
            ("Classement structuré", "Plan de classement, types de documents, métadonnées obligatoires par type, dossiers d'affaire.", "folder"),
            ("Versions et réservation", "Historique complet des versions avec leur empreinte ; réservation pendant la modification.", "layers"),
            ("Consultation", "Ouverture des PDF dans le navigateur ; les fichiers bureautiques capturés sont convertis en PDF.", "eye"),
            ("Droits et confidentialité", "Droits par dossier, trois niveaux de confidentialité, champs réservés à certains profils. Le partage avec une personne extérieure n'est pas encore livré.", "link"),
            ("Recherche", "Plein texte, métadonnées, dates, montants, types, états ; recherches enregistrées.", "search"),
        ],
        "detail_h": "Un classement que tout le monde comprend",
        "detail": "<p>La plupart des organisations ne manquent pas de documents : elles manquent d'un classement commun. ARCHIVA360 part de votre organisation réelle (Direction générale, Finance, RH, Juridique, Technique…) et la traduit en dossiers et en types de documents.</p><p>Chaque type de document porte ses propres métadonnées obligatoires. Une facture demande un fournisseur, un numéro et un montant ; un contrat, des parties et une échéance. Le classement cesse de dépendre de la mémoire de chacun.</p>",
        "detail_list": ["Arborescence type : Direction générale › Juridique › Contrats, Contentieux, Conventions", "Valeurs repérées dans le texte et proposées à l'utilisateur, qui valide", "Doublons signalés : même fichier ou contenu presque identique", "Documents liés entre eux : un contrat, ses avenants, ses factures"],
        "detail_shot": ("archiva360-classification.webp", "Capture d'écran : vue de classification des archives"),
        "faq": [
            ("Quelle différence entre la GED et l'archivage électronique ?", "La GED sert à travailler sur des documents vivants : les créer, les modifier, les faire circuler. L'archivage intervient quand un document doit être conservé selon des règles, avec intégrité, traçabilité et durée de conservation. ARCHIVA360 réunit les deux."),
            ("Peut-on reprendre nos fichiers existants ?", "Oui, c'est un service de nos équipes : dédoublonnage, classement, métadonnées, puis import. Voir notre service de migration."),
            ("Quels formats sont acceptés ?", "Tous les formats de documents courants. Les programmes et les scripts sont refusés, même renommés, et chaque organisation peut restreindre la liste. Pour la conservation longue durée, nous recommandons des formats pérennes comme le PDF/A."),
        ],
    },
    {
        "slug": "sae", "title": "Archivage électronique", "short": "Archivage électronique", "icon": "archive",
        "desc": "Conserver vos documents avec intégrité, traçabilité et durées de conservation maîtrisées, jusqu'à leur élimination ou leur versement.",
        "hero": "Un document archivé doit rester intègre et retrouvable pendant toute sa durée de conservation. ARCHIVA360 applique vos règles, calcule les échéances et trace chaque décision, jusqu'au sort final.",
        "shot": ("archiva360-situation-archives.webp", "Capture d'écran : situation des archives et échéances"),
        "features": [
            ("Empreinte à l'entrée", "Chaque fichier reçoit une empreinte SHA-256 à son dépôt, avec ses métadonnées.", "archive"),
            ("Contrôle d'intégrité", "Les empreintes sont revérifiées périodiquement et à la demande. Toute altération est signalée.", "fingerprint"),
            ("Date et heure", "Date et heure du serveur sur chaque opération. L'horodatage par un tiers de confiance n'est pas encore livré.", "clock"),
            ("Durées de conservation", "Règles par type de document, point de départ, calcul automatique des échéances.", "hourglass"),
            ("Gel juridique", "Suspension de toute modification et de toute élimination en cas de contentieux, d'audit ou d'enquête.", "lock"),
            ("Journal vérifiable", "Chaque action est inscrite dans un journal chaîné, qui ne peut être ni modifié ni effacé.", "eye"),
        ],
        "detail_h": "Du document actif au sort final, sans rupture",
        "detail": "<p>Un document suit un cycle de vie : il est créé, utilisé, consulté de temps en temps, puis conservé à long terme, versé ou éliminé. ARCHIVA360 applique les règles définies pour chaque type de document et calcule les échéances à votre place.</p><p>Quand une échéance arrive, rien n'est supprimé automatiquement. Une élimination passe par un bordereau que deux personnes valident. La fiche du document et la trace de la décision sont conservées.</p>",
        "detail_list": ["Calendrier des échéances, par règle et par période", "Bordereau d'élimination validé par deux personnes", "Bordereau de versement et export au format SEDA 2.1", "Pas de bouton « supprimer définitivement » accessible à tous"],
        "detail_shot": ("archiva360-journal-audit.webp", "Capture d'écran : journal d'audit"),
        "extra": "cycle",
        "faq": [
            ("Un document archivé électroniquement a-t-il une valeur juridique en Côte d'Ivoire ?", "Le cadre ivoirien reconnaît l'archivage électronique sécurisé (loi n°2013-546 relative aux transactions électroniques, décret n°2016-851 sur les modalités de l'archivage électronique). La valeur probante dépend des conditions de conservation : intégrité, traçabilité, durée. Nous ne présentons pas ARCHIVA360 comme conforme à un texte tant qu'un juriste ne l'a pas validé pour votre cas."),
            ("Qui fixe les durées de conservation ?", "Votre organisation, avec un archiviste et un juriste, selon votre secteur et la réglementation applicable. La plateforme applique les règles ; elle n'invente jamais une durée légale. Les durées livrées dans nos packs sont des propositions à valider."),
            ("L'export SEDA est-il validé ?", "Le paquet est produit au format SEDA 2.1 et relu par nos essais automatiques. Il n'a pas encore été validé avec un service d'archives destinataire : c'est à faire avec le vôtre."),
            ("Peut-on archiver des e-mails ?", "Oui. Les e-mails et leurs pièces jointes peuvent être capturés depuis une boîte aux lettres dédiée, puis classés et conservés comme n'importe quel document."),
        ],
    },
    {
        "slug": "records-management", "title": "Records management", "short": "Records management", "icon": "hourglass",
        "desc": "Gérer vos documents d'activité selon leur contexte, leurs responsables, leurs métadonnées et leur cycle de vie, dans l'esprit de l'ISO 15489.",
        "hero": "Le records management est ce qui fait passer une GED à une véritable plateforme d'archivage : chaque document d'activité a un contexte, un responsable, des règles et une fin de vie prévue.",
        "shot": ("archiva360-classification.webp", "Capture d'écran : vue de classification des archives"),
        "features": [
            ("Plan de classement", "Une arborescence de dossiers, avec ses droits, validée par l'archiviste.", "workflow"),
            ("Types de documents", "Pour chaque type : métadonnées, confidentialité par défaut, dossier par défaut.", "file"),
            ("Règles de conservation", "Durée d'archive courante, durée d'utilité administrative, texte de référence.", "hourglass"),
            ("Point de départ", "La date de création, de capture, ou une date portée par le document : fin de contrat, clôture d'exercice.", "calendar"),
            ("Sort final", "Élimination, tri ou conservation définitive avec versement.", "archive"),
            ("Gel", "Gel juridique d'un document ou d'un dossier, levé par une personne habilitée.", "lock"),
        ],
        "detail_h": "Un plan de classement construit avec vous",
        "detail": "<p>Nous ne livrons pas un plan de classement générique. Notre archiviste le construit avec vos services, à partir de vos documents réels et de vos obligations. Il est ensuite paramétré dans ARCHIVA360 et documenté.</p><p>Les métadonnées font partie des concepts fondamentaux du records management selon l'ISO 15489. Chaque type de document reçoit les siennes, que vous définissez sans développement.</p>",
        "detail_list": ["Plan de classement validé et paramétré", "Référentiel des durées de conservation", "Classification archivistique par thésaurus", "Documentation remise à l'organisation"],
        "detail_shot": ("archiva360-situation-archives.webp", "Capture d'écran : situation des archives et échéances"),
        "extra": "cycle",
        "faq": [
            ("Faut-il un archiviste dans notre organisation ?", "Ce n'est pas obligatoire au démarrage. ADA met à disposition un archiviste pour concevoir les règles, puis forme un référent interne. À terme, un responsable documentaire identifié reste une bonne pratique."),
            ("Le records management s'applique-t-il aussi au papier ?", "Les règles de conservation s'appliquent au document, qu'il soit numérique ou papier, et sa fiche indique où se trouve l'original. Le suivi des boîtes par étiquette et par code n'est pas encore livré."),
        ],
    },
    {
        "slug": "capture-numerisation", "title": "Capture et numérisation", "short": "Capture et numérisation", "icon": "scan",
        "desc": "Importer, lire le texte, séparer les lots et proposer l'indexation : le papier devient une information exploitable.",
        "hero": "Un document scanné sans OCR ni métadonnées n'est qu'une image. ARCHIVA360 transforme chaque page capturée en document lisible, classé et retrouvable.",
        "shot": ("archiva360-validation-capture.webp", "Capture d'écran : validation d'une pièce capturée"),
        "features": [
            ("Dépôt et import en lot", "Les fichiers de votre scanner arrivent dans un casier par dépôt ou par dossier surveillé ; photo depuis le téléphone avec ARCHIVA GO.", "scan"),
            ("OCR", "Lecture du texte des documents imprimés, en français, en anglais et en arabe, y compris dans un même document.", "file"),
            ("Pages blanches, floues ou à l'envers", "Les pages blanches sont retirées, les pages à l'envers ou couchées redressées ; une page floue, sombre ou de faible résolution est signalée et la pièce n'est jamais classée sans contrôle.", "check-circle"),
            ("PDF/A et contrôle qualité", "Les scans sortent en PDF/A-2b, validé par l'outil de référence veraPDF. Chaque lot est contrôlé sur un échantillon tiré au hasard, accepté ou refusé selon un seuil.", "shield"),
            ("Inventaire avant le scan", "Les fonds sont recensés, classés par priorité et décidés (numériser, garder, éliminer, verser) : on ne paie pas la numérisation de ce qui devait être éliminé.", "library"),
            ("Séparation des lots", "Des intercalaires à code séparent les dossiers d'un même lot.", "layers"),
            ("Indexation proposée", "Le type de document est reconnu et les champs sont extraits d'après des règles que vous paramétrez ; l'opérateur valide.", "database"),
            ("E-mail, flux et API", "Boîtes aux lettres dédiées, flux XML de vos applications métier et API.", "api"),
        ],
        "detail_h": "Exemple : un lot de factures",
        "detail": "<p>Un opérateur dépose un lot de factures scannées dans un casier. ARCHIVA360 lit chaque document, reconnaît qu'il s'agit d'une facture d'après vos règles, et extrait les champs que vous avez définis : numéro, date, fournisseur, montant.</p><p>L'opérateur voit la pièce et les valeurs proposées côte à côte, corrige si besoin et valide. Les factures sont alors retrouvables par fournisseur, par montant ou par période. Si tout est valide, le classement peut se faire sans intervention.</p>",
        "detail_list": ["Règles de reconnaissance par mots-clés, par type de document", "Règles d'extraction par champ", "Classement automatique quand toutes les valeurs sont valides", "Supervision de la chaîne de capture, attestation de numérisation, tableau de bord du programme"],
        "detail_shot": ("archiva360-inventaire-fonds.webp", "Capture d'écran : inventaire des fonds avant numérisation"),
        "chain": True,
        "faq": [
            ("Vous numérisez aussi pour nous ?", "Oui. Notre centre de numérisation d'Abidjan prend en charge vos fonds, ou nos équipes interviennent sur site. Voir le service Numérisation."),
            ("Quels scanners sont pris en charge ?", "ARCHIVA360 reçoit les fichiers produits par le scanner (PDF, TIFF, images), quelle que soit sa marque. Il ne pilote pas le scanner lui-même."),
            ("Et les documents manuscrits ?", "L'OCR donne de bons résultats sur les documents imprimés. Pour les manuscrits, nous proposons une indexation manuelle par nos opérateurs."),
        ],
    },
    {
        "slug": "archives-physiques", "title": "Archives physiques", "short": "Archives physiques", "icon": "box",
        "desc": "Savoir où se trouve l'original papier de chaque document. Le suivi complet des boîtes, par étiquette et par code, est en préparation.",
        "hero": "Beaucoup de dossiers sont hybrides : une partie papier, une partie numérique. ARCHIVA360 indique dès aujourd'hui où se trouve l'original ; le suivi des boîtes et de leurs mouvements est la prochaine étape.",
        "shot": ("archiva360-localisation.webp", "Capture d'écran : emplacements physiques des originaux papier"),
        "features": [
            ("Localisation", "Site, salle, épi, travée, tablette, boîte : chaque emplacement a sa cote. <b>Disponible.</b>", "map-pin"),
            ("Lien papier–numérique", "La fiche du document indique où se trouve l'original. <b>Disponible.</b>", "link"),
            ("Mêmes règles de conservation", "L'échéance du document vaut pour son original papier. <b>Disponible.</b>", "hourglass"),
            ("Étiquettes et QR codes", "Étiquettes imprimables pour boîtes et étagères, lecture avec le téléphone. <b>Prévu.</b>", "qr"),
            ("Mouvements tracés", "Sorties, prêts, retours, transferts. <b>Prévu.</b>", "refresh"),
            ("Demandes de communication", "Un utilisateur demande un dossier, l'archiviste le prépare, le retour est suivi. <b>Prévu.</b>", "inbox"),
        ],
        "detail_h": "Le papier compte aussi",
        "detail": "<p>La plateforme ne se contente pas de dire « document numérique disponible ». Elle indique aussi où se trouve l'original : site, salle, épi, travée, tablette, boîte.</p><p>Nous préférons être clairs : la gestion des boîtes elles-mêmes (identifiant, étiquette, prêts, récolement) n'est pas encore dans le produit. En attendant, nos équipes réalisent l'inventaire et l'organisation de vos archives physiques, et en reportent la localisation dans ARCHIVA360.</p>",
        "detail_list": ["Inventaire des fonds existants par nos équipes", "Arborescence des emplacements paramétrable", "Localisation reportée sur la fiche de chaque document", "Étiquettes, prêts et récolement : prévus"],
        "detail_shot": ("archiva-go-mobile.webp", "Application ARCHIVA GO"),
        "faq": [
            ("Vous stockez nos archives papier ?", "Notre offre porte d'abord sur l'organisation, l'inventaire et le suivi de vos archives physiques, chez vous. Le stockage externalisé est à étudier selon vos volumes."),
        ],
    },
    {
        "slug": "ia-documentaire", "title": "Assistance documentaire", "short": "Assistance documentaire", "icon": "sparkles",
        "desc": "Lecture du texte, classement proposé, valeurs repérées, doublons et recherche avec vos mots : calculés sur votre serveur, sous contrôle humain.",
        "hero": "L'assistant d'ARCHIVA360 lit vos documents et vous fait des propositions. Avec une règle simple : il propose, vous décidez. Et aucun document ne quitte votre serveur.",
        "shot": ("archiva360-assistant.webp", "Capture d'écran : l'assistant documentaire"),
        "features": [
            ("Lecture du texte", "OCR des documents scannés et des photos.", "file"),
            ("Classement proposé", "Un dossier et des mots-clés, d'après les documents voisins déjà classés.", "folder"),
            ("Valeurs repérées", "Dates, montants, e-mails et téléphones trouvés dans le texte pour les champs encore vides.", "database"),
            ("Recherche avec vos mots", "« Les factures de plus de 2 millions reçues en mars 2026 » devient des critères de recherche.", "search"),
            ("Phrases clés", "Les phrases marquantes d'un document. Le résumé rédigé par un modèle de langage est une option, fermée par défaut.", "files"),
            ("Doublons", "Même fichier, ou contenu presque identique.", "layers"),
        ],
        "detail_h": "Il propose. Il ne décide pas.",
        "detail": "<p>L'assistant ne modifie rien de lui-même : chaque proposition est à accepter. Il respecte les droits de la personne : un document n'est comparé qu'à ceux qu'elle peut voir.</p><p>Nous préférons le dire clairement : ce n'est pas une intelligence artificielle générative. Il ne converse pas, ne compare pas deux contrats et ne construit pas de chronologie. Ces fonctions sont prévues ; elles ne sont pas livrées.</p>",
        "detail_list": ["Tout est calculé sur votre serveur, sans service extérieur", "Chaque proposition acceptée est inscrite au journal d'audit", "Résumé rédigé : en option, avec un modèle installé chez vous ou extérieur", "Assistant conversationnel, comparaison, chronologie : prévus"],
        "detail_shot": ("archiva360-recherche.webp", "Capture d'écran : recherche avec vos mots"),
        "faq": [
            ("Nos documents servent-ils à entraîner un modèle d'IA ?", "Non. L'assistant ne repose pas sur un modèle entraîné : ce sont des calculs faits sur votre serveur, sur vos seuls documents."),
            ("Fonctionne-t-il sur une installation sur site ?", "Oui, entièrement. Seule l'option de résumé rédigé peut faire appel à un service extérieur, si vous le décidez ; un document confidentiel ne lui est jamais envoyé."),
        ],
    },
    {
        "slug": "securite", "title": "Sécurité", "short": "Sécurité", "icon": "shield",
        "desc": "Double authentification, droits fins, journal vérifiable, filtrage des fichiers, sauvegarde et essai de restauration.",
        "hero": "Incendie, dégât des eaux, rançongiciel, suppression accidentelle : vos archives doivent y survivre. Voici ce qu'ARCHIVA360 fait aujourd'hui pour cela, et ce qui reste à faire.",
        "shot": ("archiva360-profils-droits.webp", "Capture d'écran : profils et droits"),
        "features": [
            ("Chiffrement", "Les échanges sont chiffrés (HTTPS), ainsi que les secrets saisis à l'écran. Le chiffrement des fichiers au repos n'est pas encore livré.", "lock"),
            ("Double authentification et connexion unique", "Code d'une application sur téléphone, imposable par profil ; annuaire LDAP et OpenID Connect.", "key"),
            ("Droits fins", "Profils cumulables, droits par dossier, niveaux de confidentialité, espaces strictement isolés par organisation.", "users"),
            ("Filtrage des fichiers", "Les programmes et les scripts sont refusés, même renommés. Ce n'est pas un antivirus.", "shield"),
            ("Sauvegarde et restauration", "Sauvegarde quotidienne, copie hors du serveur, essai de restauration sans risque.", "hard-drive"),
            ("Alertes", "Service arrêté, disque presque plein, sauvegarde trop ancienne, échecs de connexion répétés : alerte par e-mail.", "alert"),
        ],
        "detail_h": "Ce qui est vérifié, et ce qui ne l'est pas",
        "detail": "<p>En Afrique comme ailleurs, les archives disparaissent rarement par manque de logiciel : elles disparaissent dans un incendie, une inondation ou une attaque par rançongiciel. La première protection est une sauvegarde hors du site, dont la restauration a été essayée.</p><p>Nous avons mené une revue de sécurité interne du produit. Elle ne remplace pas un audit indépendant ni un essai d'intrusion, que nous recommandons avant toute mise en service sensible.</p>",
        "detail_list": ["Journal d'audit chaîné, vérifiable à l'écran", "Politique de mots de passe, session limitée, verrouillage après cinq échecs", "Aucun document gardé sur les téléphones", "Coffre-fort chiffré, réplication, haute disponibilité : prévus", "Audit indépendant et essai d'intrusion : à réaliser"],
        "detail_shot": ("archiva360-controle-integrite.webp", "Capture d'écran : contrôle d'intégrité"),
        "faq": [
            ("Où sont hébergées nos données ?", "Selon votre choix : dans votre propre infrastructure, ou sur un serveur hébergé par ADA. Nous vous indiquons toujours le lieu d'hébergement avant de commencer."),
            ("Êtes-vous certifiés ISO 27001 ?", "Non. ISO 27001 nous sert de référentiel de conception. Nous ne revendiquons aucune certification tant qu'elle n'a pas été obtenue auprès d'un organisme accrédité."),
        ],
    },
    {
        "slug": "preservation-numerique", "title": "Préservation numérique", "short": "Préservation numérique", "icon": "layers",
        "desc": "Maintenir l'accès à vos documents sur des décennies malgré l'évolution des logiciels, des formats et des supports : une démarche que nous menons avec vous.",
        "hero": "Un fichier créé aujourd'hui peut devenir illisible dans 20 ans. La préservation numérique est d'abord une démarche, que nos archivistes conduisent avec vous ; ARCHIVA360 en outille aujourd'hui une partie.",
        "shot": ("archiva360-controle-integrite.webp", "Capture d'écran : contrôle d'intégrité"),
        "features": [
            ("Contrôle d'intégrité", "Vérification périodique des empreintes de tous les fichiers. <b>Disponible.</b>", "fingerprint"),
            ("Formats pérennes", "Conversion des fichiers bureautiques en PDF/A à la capture. <b>Disponible.</b>", "file"),
            ("Historique des versions", "Chaque version garde son auteur, sa date et son empreinte. <b>Disponible.</b>", "database"),
            ("Versement", "Bordereau de versement et paquet au format SEDA 2.1. <b>Disponible, à valider avec le service d'archives destinataire.</b>", "archive"),
            ("Identification et validation des formats", "Reconnaître précisément chaque format et vérifier sa conformité. <b>Prévu.</b>", "search"),
            ("Migration de formats", "Migration planifiée vers de nouveaux formats et supports. <b>Prévu.</b>", "refresh"),
        ],
        "detail_h": "Le modèle OAIS comme référence",
        "detail": "<p>Le modèle OAIS (ISO 14721) est la référence internationale de la préservation à long terme. Il décrit l'entrée des documents dans l'archive, leur stockage, la gestion de leurs données, l'accès, et leur migration vers de nouveaux supports et formats.</p><p>ARCHIVA360 ne couvre pas encore toutes ces fonctions. Pour les fonds historiques et patrimoniaux, nous construisons avec vous un plan de préservation, et nous vous disons ce que l'outil prend en charge et ce qui relève d'une procédure.</p>",
        "detail_list": ["Empreintes vérifiées périodiquement", "PDF/A pour les documents bureautiques capturés", "Paquets de versement SEDA", "Stockage redondant, migration, portail de consultation : prévus"],
        "detail_shot": ("archiva360-journal-audit.webp", "Capture d'écran : journal d'audit"),
        "faq": [
            ("La préservation concerne-t-elle toutes les organisations ?", "Surtout celles qui conservent des documents plus de 10 ans : administrations, universités, banques, patrimoine. Pour les autres, un bon format de conservation et un contrôle d'intégrité suffisent souvent."),
        ],
    },
    {
        "slug": "workflow-courrier", "title": "Circuits, courrier et parapheur", "short": "Circuits et courrier", "icon": "workflow",
        "desc": "Des circuits de validation dessinés à l'écran, la gestion du courrier arrivé et départ, et un parapheur pour viser et signer.",
        "hero": "Un contrat déposé par un agent passe par le juridique, puis par la direction qui le signe au parapheur, et suit ensuite sa règle de conservation. Sans e-mail perdu, sans parapheur égaré.",
        "shot": ("archiva360-circuit.webp", "Capture d'écran : suivi d'un circuit de validation"),
        "features": [
            ("Concepteur visuel", "Vous dessinez le circuit à l'écran : étapes, branches parallèles, décisions.", "workflow"),
            ("Délais et relances", "Délai par étape, relances automatiques, délégation en cas d'absence, transfert de tâche.", "clock"),
            ("Courrier", "Courrier arrivé, départ et interne : enregistrement, affectation, traitement, réponse, registres.", "inbox"),
            ("Parapheur et signature", "Visa et signature simple avec spécimen ou tracé, en lot, avec code de vérification. La signature par certificat n'est pas encore livrée.", "pen"),
            ("Notifications", "À l'écran, par e-mail et sur le téléphone : traitez une tâche ou signez depuis ARCHIVA GO.", "smartphone"),
            ("Traçabilité", "Chaque décision, refus ou commentaire est inscrit au journal d'audit.", "eye"),
        ],
        "detail_h": "Du dépôt à la conservation",
        "detail": "<p>Un agent dépose un contrat. Le responsable juridique le contrôle, la direction le signe au parapheur, le document devient applicable et suit sa règle de conservation. Chaque étape est tracée.</p><p>La Côte d'Ivoire dispose d'un cadre réglementaire pour l'écrit et la signature électroniques (décret n°2014-106). La signature d'ARCHIVA360 est aujourd'hui une signature simple : elle identifie le signataire par son compte et son mot de passe, et scelle le document par une empreinte. La signature par certificat, avec un prestataire de confiance, est prévue.</p>",
        "detail_list": ["Circuits prêts à l'emploi dans les packs : contrats, factures, marchés, inscriptions", "Registre du courrier avec numérotation chronologique", "Suivi des circuits et des délais", "Vérification publique d'un document signé, par son code"],
        "detail_shot": ("archiva-go-mobile.webp", "Tâches et parapheur sur ARCHIVA GO"),
        "faq": [
            ("La signature a-t-elle une valeur juridique ?", "C'est une signature simple. Sa valeur dépend de votre contexte et doit être appréciée par un juriste. Pour les actes qui exigent une signature avancée ou qualifiée, il faut un certificat délivré par un prestataire reconnu : ce n'est pas encore dans le produit."),
            ("Peut-on garder notre outil de signature actuel ?", "Pas encore : ARCHIVA360 ne se connecte aujourd'hui à aucun outil de signature extérieur."),
        ],
    },
]


def _cycle():
    return ('<h3 class="mt-l">Le cycle de vie d\'un document</h3><div class="retention-demo">'
            '<div>Créé</div><div>Actif</div><div>Semi-actif</div><div>Archivé</div><div>Conservation longue</div><div>Sort final</div></div>'
            '<p class="has-small-font-size has-muted-color">Durées possibles : 5, 10, 20, 30 ans ou permanent, selon les règles de l\'organisation et le cadre juridique applicable.</p>')


def _chain():
    stages = ["Archives physiques", "Préparation", "Classement", "Numérisation", "OCR", "Contrôle qualité", "Indexation", "Importation", "Archivage électronique"]
    return '<ol class="chain mt-l">' + "".join(f"<li><b>{s}</b></li>" for s in stages) + "</ol>"


def build():
    add(Page(
        "solutions", "Solutions",
        description="GED, archivage électronique, records management, numérisation, archives physiques, assistance documentaire, sécurité et préservation numérique : les solutions ADA.",
        hero=page_hero("Une chaîne complète pour vos documents, du carton à la préservation",
                       "Archives papier, numérisation, organisation, GED, archivage électronique, conservation, recherche, preuve et préservation longue durée : ADA couvre chaque étape, avec une seule plateforme et un seul interlocuteur.",
                       [("Solutions", None)], "Solutions",
                       buttons(btn("Demander un audit", "~/contact/?sujet=audit", "white"), btn("Voir ARCHIVA360", "~/archiva360/", "outline")),
                       media=img("archiva360-tableau-de-bord.webp", "Tableau de bord ARCHIVA360", frame=True, lazy=False)),
        body=section(intro("Ne pas confondre GED et archivage", "C'est essentiel. La GED sert à travailler sur les documents ; l'archivage électronique à les conserver avec valeur de preuve ; le records management à gérer leur cycle de vie ; la préservation numérique à les garder lisibles dans la durée. Une vraie plateforme combine les quatre.", "Nos solutions")
                     + cols(*[card(s["short"], s["desc"], s["icon"], f"~/solutions/{s['slug']}/") for s in SOLUTIONS], n=3))
        + section(intro("Pourquoi une seule chaîne ?", "Parce que la plupart des projets échouent aux coutures : entre le prestataire qui scanne, le logiciel qui stocke et l'hébergeur qui sauvegarde. ADA prend la responsabilité de toute la chaîne.", center=True)
                  + '<ol class="chain">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in [
                      ("Archives papier", "Inventaire et préparation"), ("Numérisation", "Scan et contrôle qualité"), ("Organisation", "Plan de classement"),
                      ("GED", "Travail au quotidien"), ("Archivage électronique", "Règles et traçabilité"), ("Conservation", "Cycle de vie maîtrisé"),
                      ("Recherche", "Plein texte et métadonnées"), ("Preuve", "Empreinte et journal vérifiable"), ("Préservation", "Formats pérennes et intégrité")]) + "</ol>", "mist")
        + section(cta_band("Vous ne savez pas par où commencer ?", "Évaluez la maturité documentaire de votre organisation en 20 questions, puis parlons-en.",
                           btn("Faire le Document Health Check", "~/ressources/document-health-check/", "white"))),
        crumbs=None, nav="solutions"))

    for i, s in enumerate(SOLUTIONS):
        feats = cols(*[feature(t, d, ic) for t, d, ic in s["features"]], n=3, cls="gap-lg")
        extra = _cycle() if s.get("extra") == "cycle" else ""
        chain = _chain() if s.get("chain") else ""
        related = [x for x in SOLUTIONS if x["slug"] != s["slug"]]
        related = [related[(i + k) % len(related)] for k in range(3)]
        body = (
            section(intro(f"Ce que couvre la solution {s['short']}", s["desc"], "Fonctionnalités") + feats)
            + section(media_text(img(s["detail_shot"][0], s["detail_shot"][1], *( (420, 860) if "mobile" in s["detail_shot"][0] else (1600, 1000) ), frame="mobile" not in s["detail_shot"][0], cls="is-mobile" if "mobile" in s["detail_shot"][0] else ""),
                                 f'<span class="eyebrow">Dans ARCHIVA360</span><h2>{s["detail_h"]}</h2>{s["detail"]}{ul(s["detail_list"])}'
                                 + buttons(btn("Demander une démonstration", "~/archiva360/demo/"), btn("Voir les modules", "~/archiva360/modules/", "outline"))) + extra + chain, "mist")
            + section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                      + intro("Questions fréquentes", "Vous ne trouvez pas votre réponse ? Écrivez-nous, un spécialiste vous répond.", "FAQ")
                      + btn("Poser une question", "~/contact/?sujet=question", "outline")
                      + f'</div><div class="wp-block-column">{faq(s["faq"])}</div></div>')
            + section(intro("Solutions associées", "", "Aller plus loin") + cols(*[card(r["short"], r["desc"], r["icon"], f"~/solutions/{r['slug']}/") for r in related], n=3), "mist", "is-compact")
        )
        add(Page(
            f"solutions/{s['slug']}", s["title"], body,
            description=s["desc"],
            hero=page_hero(s["title"], s["hero"], [("Solutions", "solutions/"), (s["short"], None)], "Solution",
                           buttons(btn("Demander un audit", "~/contact/?sujet=audit", "white"), btn("Voir une démo", "~/archiva360/demo/", "outline")),
                           media=img(s["shot"][0], s["shot"][1], frame=True, lazy=False)),
            nav="solutions"))

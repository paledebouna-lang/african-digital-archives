from .core import (Page, add, section, intro, cols, card, feature, ul, img, media_text, cta_band, btn, buttons,
                   faq, page_hero, notice, chips, tiles, MENU)
from .icons import icon

SECTORS = [
    {
        "slug": "gouvernement", "name": "Gouvernement et collectivités", "short": "Gouvernement", "icon": "landmark", "edition": "Government",
        "lead": "Ministères, mairies, préfectures, collectivités, établissements publics, tribunaux et agences : moderniser la gestion des archives publiques, dans le respect des règles d'accès et de communicabilité.",
        "challenges": ["Des décennies d'archives papier dans des locaux exposés à l'humidité, au feu et aux nuisibles", "Des actes administratifs et registres difficiles à retrouver", "Des exigences de souveraineté des données", "Des demandes d'accès des citoyens à traiter"],
        "docs": ["Actes administratifs", "Délibérations", "Registres d'état civil", "Arrêtés et décisions", "Marchés publics", "Courrier officiel", "Dossiers du personnel", "Plans et cadastre", "Archives historiques"],
        "features": [("Installation chez vous", "Sur votre propre infrastructure ou sur un serveur dédié : chaque administration dispose de son espace isolé.", "server"),
                     ("Gestion du courrier", "Enregistrement, affectation, traitement et archivage du courrier entrant et sortant.", "inbox"),
                     ("Délibérations, marchés, guichet", "Des modules prêts à l'emploi pour les instances, les marchés publics et les demandes des usagers. Le portail ouvert aux citoyens est prévu.", "globe"),
                     ("Archivage réglementaire", "Règles de conservation par type d'acte, sort final, versement aux archives historiques.", "archive")],
        "case": ("Exemple : une mairie et ses 3 millions de pages", "Audit, classement, inventaire, numérisation, OCR, indexation, contrôle qualité, import dans ARCHIVA360, création des règles de conservation. Résultat : un document retrouvé en quelques secondes au lieu d'heures de recherche dans les armoires.", "blog/numeriser-3-millions-de-pages-methode/"),
        "shot": "archiva360-archives-physiques.webp",
    },
    {
        "slug": "banque", "name": "Banque et microfinance", "short": "Banque", "icon": "bank", "edition": "Enterprise",
        "lead": "Dossiers clients, crédits, garanties, conformité : des volumes considérables, des obligations de conservation strictes et une exigence absolue de confidentialité.",
        "challenges": ["Des dossiers de crédit dispersés entre agences et siège", "Des contrôles et audits qui exigent de retrouver vite une pièce", "Des pièces d'identité et données personnelles à protéger", "Des garanties dont les échéances doivent être suivies"],
        "docs": ["Dossiers d'ouverture de compte", "Pièces d'identité (KYC)", "Contrats de crédit", "Garanties et sûretés", "Relevés", "Correspondances", "Rapports d'audit", "Dossiers du personnel"],
        "features": [("Confidentialité", "Droits par dossier, trois niveaux de confidentialité, double authentification, journal de chaque accès. Le coffre-fort chiffré est prévu.", "lock"),
                     ("Intégration au système d'information", "API, CMIS et flux XML pour vos applications ; annuaire et connexion unique.", "api"),
                     ("Échéances", "Une alerte avant l'échéance d'un contrat ou d'une garantie, selon les règles que vous définissez ; les échéances de conservation au calendrier.", "clock"),
                     ("Audit trail", "Qui a consulté quel dossier, et quand : prêt pour les contrôles.", "eye")],
        "case": ("La recherche au service de la conformité", "« Toutes les garanties expirant avant le 31/12 », « Dossiers de crédit supérieurs à 50 millions FCFA » : la recherche traduit la phrase en critères et répond dans le respect des droits de chacun.", "solutions/ia-documentaire/"),
        "shot": "archiva360-security-center.webp",
    },
    {
        "slug": "assurance", "name": "Assurance", "short": "Assurance", "icon": "umbrella", "edition": "Enterprise",
        "lead": "Polices, avenants, déclarations de sinistre, expertises, pièces justificatives : accélérer la gestion des dossiers tout en garantissant leur conservation.",
        "challenges": ["Des dossiers sinistres composés de dizaines de pièces hétérogènes", "Des délais de traitement qui dépendent de la recherche de documents", "Des durées de conservation longues après la fin des contrats", "Des échanges nombreux avec experts, courtiers et assurés"],
        "docs": ["Polices et avenants", "Déclarations de sinistre", "Rapports d'expertise", "Photos et vidéos", "Factures de réparation", "Correspondances", "Quittances"],
        "features": [("Dossier sinistre unique", "Toutes les pièces d'un sinistre réunies, liées à la police, visibles par les bons intervenants.", "folder"),
                     ("Extraction proposée", "Le texte des déclarations et des factures est lu ; les valeurs sont proposées d'après vos règles, et l'opérateur valide.", "sparkles"),
                     ("Circuits de validation", "Circuits d'indemnisation dessinés à l'écran : étapes, décisions, validations et signature au parapheur.", "workflow"),
                     ("Documents audiovisuels", "Photos, vidéos et enregistrements conservés comme des documents, avec métadonnées. Ils ne se lisent pas encore dans le navigateur.", "play")],
        "case": ("Des circuits adaptés aux montants", "Un circuit peut prévoir une étape de décision qui envoie les dossiers importants vers une validation supplémentaire. Le dossier clos suit ensuite sa règle de conservation.", "solutions/workflow-courrier/"),
        "shot": "archiva360-workflow.webp",
    },
    {
        "slug": "sante", "name": "Santé", "short": "Santé", "icon": "heart-pulse", "edition": "Enterprise ou Government",
        "lead": "Hôpitaux, cliniques et laboratoires : des dossiers et comptes rendus sensibles, qui exigent un niveau de confidentialité et de protection des données particulièrement élevé.",
        "challenges": ["Des dossiers patients papier volumineux et difficiles à partager entre services", "Des données de santé soumises à une protection renforcée", "Des examens et images à conserver sur de longues durées", "Des documents administratifs et financiers à côté des dossiers médicaux"],
        "docs": ["Dossiers patients", "Comptes rendus", "Résultats d'examens", "Imagerie", "Prescriptions", "Consentements", "Documents administratifs", "Dossiers du personnel"],
        "features": [("Accès extrêmement contrôlé", "Droits par dossier et par profil, niveaux de confidentialité, double authentification imposable par profil.", "lock"),
                     ("Protection des données", "Conçue en tenant compte de la loi ivoirienne n°2013-450 sur les données personnelles ; la conformité de votre projet est à valider avec un juriste.", "shield"),
                     ("Hébergement maîtrisé", "Installation sur site ou sur un serveur dédié pour les établissements qui le souhaitent.", "server"),
                     ("Traçabilité complète", "Chaque consultation de dossier est enregistrée et contrôlable.", "eye")],
        "case": ("Un module sur mesure pour votre établissement", "Il n'existe pas encore de module santé prêt à l'emploi. Nous le construisons avec vous, sans développement : types de dossiers, métadonnées, circuits et droits d'accès, après l'étude de protection des données.", "solutions/securite/"),
        "shot": "archiva360-security-center.webp",
        "note": "Les projets dans le secteur de la santé font systématiquement l'objet d'une étude préalable de protection des données, menée avec votre délégué à la protection des données et un juriste.",
    },
    {
        "slug": "education", "name": "Éducation et recherche", "short": "Éducation", "icon": "graduation", "edition": "Cloud, Enterprise ou Government",
        "lead": "Universités, grandes écoles, établissements scolaires et centres de formation : des dossiers étudiants et des diplômes à conserver parfois pour toujours.",
        "challenges": ["Des demandes d'attestations et de relevés qui mobilisent les services de scolarité", "Des diplômes et procès-verbaux à conserver à titre permanent", "Des mémoires et thèses à rendre consultables", "Des dossiers enseignants et administratifs dispersés"],
        "docs": ["Dossiers étudiants", "Diplômes", "Relevés de notes", "Inscriptions", "Procès-verbaux de délibération", "Mémoires et thèses", "Dossiers enseignants", "Archives administratives"],
        "features": [("Pack Scolarité", "Un module prêt à l'emploi pour les dossiers étudiants, diplômes, relevés, inscriptions et procès-verbaux.", "graduation"),
                     ("Vérification des diplômes", "Une page publique, sans compte : avec le code porté par le diplôme, un employeur vérifie qu'il a bien été délivré.", "fingerprint"),
                     ("Bibliothèque numérique", "Mémoires et thèses retrouvés en plein texte par les personnes habilitées. La consultation ouverte au public est prévue.", "library"),
                     ("Conservation permanente", "Conservation définitive des registres et procès-verbaux, avec contrôle d'intégrité périodique.", "layers")],
        "case": ("Un diplôme vérifiable en quelques secondes", "Chaque diplôme signé dans ARCHIVA360 reçoit un code de vérification. Sur une page publique, un employeur saisit ce code et voit si le diplôme a bien été délivré, et à qui.", "solutions/workflow-courrier/"),
        "shot": "archiva360-recherche-intelligente.webp",
    },
    {
        "slug": "industrie", "name": "Industrie, énergie et BTP", "short": "Industrie", "icon": "factory", "edition": "Enterprise",
        "lead": "Construction, mines, pétrole, énergie, télécoms, industrie : des plans, études, permis, certificats et rapports d'inspection qui doivent suivre les installations pendant des décennies.",
        "challenges": ["Des plans grands formats et dessins techniques uniquement sur papier", "Des versions multiples d'un même plan", "Des rapports d'inspection et de maintenance à produire lors des contrôles", "Des chantiers éloignés avec une connexion limitée"],
        "docs": ["Plans et dessins techniques", "Études", "Rapports", "Permis", "Certificats", "Rapports d'inspection", "Dossiers de maintenance", "Contrats de marché"],
        "features": [("Numérisation grands formats", "Scanners de plans et grands formats dans notre centre d'Abidjan.", "scan"),
                     ("Gestion des versions", "Un seul plan de référence, l'historique complet des révisions.", "layers"),
                     ("Capture sur chantier", "Avec ARCHIVA GO, la photo d'un document part dans la capture. Une connexion est nécessaire : rien n'est gardé sur le téléphone.", "smartphone"),
                     ("Documents liés", "Un équipement, ses plans, ses certificats et ses rapports de maintenance reliés.", "link")],
        "case": ("Un dossier par ouvrage", "Chaque ouvrage ou installation dispose d'un dossier structuré : études, plans, permis, réception, maintenance. Il se transmet sans perte d'un exploitant à l'autre.", "services/numerisation/"),
        "shot": "archiva360-plan-de-classement.webp",
    },
    {
        "slug": "immobilier", "name": "Immobilier et foncier", "short": "Immobilier", "icon": "home", "edition": "Cloud ou Enterprise",
        "lead": "Promoteurs, agences, gestionnaires, notaires et services fonciers : des titres, actes, plans et permis dont la perte peut coûter très cher.",
        "challenges": ["Des titres de propriété et actes originaux uniques", "Des dossiers de vente composés de nombreuses pièces", "Des plans et permis à retrouver des années après", "Des litiges fonciers qui exigent la preuve des documents"],
        "docs": ["Titres fonciers", "Actes", "Contrats de vente et de bail", "Plans", "Permis de construire", "Dossiers techniques", "Photos", "Expertises"],
        "features": [("Originaux suivis", "La fiche de chaque document indique où se trouve l'original papier. Le suivi des prêts est prévu.", "box"),
                     ("Preuve d'intégrité", "Empreinte de chaque fichier et journal vérifiable. L'horodatage par un tiers de confiance est prévu.", "fingerprint"),
                     ("Dossier par bien", "Toutes les pièces d'un bien réunies, du titre aux photos.", "home"),
                     ("Accès maîtrisé", "Droits par dossier pour vos équipes. Le partage avec une personne extérieure (acquéreur, notaire, banque) n'est pas encore livré.", "link")],
        "case": ("Connecté à votre écosystème", "ARCHIVA360 peut se connecter à vos outils de gestion immobilière par API, pour que les pièces de chaque bien arrivent dans son dossier documentaire.", "solutions/ged/"),
        "shot": "archiva360-archives-physiques.webp",
    },
    {
        "slug": "juridique", "name": "Juridique", "short": "Juridique", "icon": "scale", "edition": "Cloud ou Enterprise",
        "lead": "Cabinets d'avocats, notaires, directions juridiques : contrats, statuts, procès-verbaux, contentieux, décisions et propriété intellectuelle.",
        "challenges": ["Des contrats dont il faut suivre les échéances et obligations", "Des dossiers de contentieux volumineux", "Des documents confidentiels à protéger strictement", "Des versions de contrats difficiles à comparer"],
        "docs": ["Contrats", "Statuts", "Procès-verbaux", "Contentieux", "Actes", "Décisions", "Propriété intellectuelle", "Licences", "Conventions"],
        "features": [("Contrats et instances", "Des modules prêts à l'emploi pour les contrats et pour les procès-verbaux et délibérations ; d'autres se construisent sans développement.", "scale"),
                     ("Recherche dans les contrats", "Plein texte, parties, dates et montants. L'analyse des clauses et la comparaison de deux versions sont prévues.", "sparkles"),
                     ("Gel juridique", "Suspension des destructions pour les dossiers en contentieux.", "lock"),
                     ("Signature électronique", "Circuits de validation et signature simple au parapheur. La signature par certificat est prévue.", "pen")],
        "case": ("Un dossier de contentieux à l'abri", "Les pièces d'un contentieux sont réunies dans un dossier d'affaire et placées sous gel juridique : aucune modification, aucune élimination tant que le gel n'est pas levé par une personne habilitée.", "solutions/sae/"),
        "shot": "archiva360-archiva-ai.webp",
    },
    {
        "slug": "ong", "name": "ONG et organismes internationaux", "short": "ONG", "icon": "hands", "edition": "Cloud ou Enterprise",
        "lead": "ONG, associations, agences de coopération et organismes internationaux : des dossiers de projets, de financement et d'audit à tenir à la disposition des bailleurs.",
        "challenges": ["Des pièces justificatives exigées par les bailleurs lors des audits", "Des équipes réparties dans plusieurs pays", "Des projets terminés dont il faut conserver la mémoire", "Des budgets contraints"],
        "docs": ["Conventions de financement", "Rapports d'activité", "Pièces justificatives", "Rapports d'audit", "Contrats", "Données de terrain", "Photos et vidéos"],
        "features": [("Multi-pays", "Un espace, plusieurs bureaux pays, des droits adaptés à chacun.", "globe"),
                     ("Prêt pour l'audit", "Pièces justificatives classées par projet, bailleur et ligne budgétaire, avec les métadonnées que vous définissez.", "check-circle"),
                     ("Français et anglais", "Interface bilingue pour les équipes et les partenaires.", "users"),
                     ("Offre Cloud", "Démarrage sans infrastructure : ADA héberge, sauvegarde et met à jour.", "cloud")],
        "case": ("Un audit bailleur préparé en quelques heures", "Toutes les pièces d'un projet réunies et classées. L'auditeur reçoit un compte en lecture seule, limité aux dossiers du projet, que vous fermez après l'audit ; ses consultations sont inscrites au journal.", "solutions/sae/"),
        "shot": "archiva360-audit-trail.webp",
    },
    {
        "slug": "patrimoine", "name": "Patrimoine et culture", "short": "Patrimoine", "icon": "library", "edition": "Heritage",
        "lead": "Bibliothèques, musées, centres de documentation, archives historiques : numériser, préserver et rendre accessible la mémoire de l'Afrique.",
        "challenges": ["Des fonds anciens fragiles, menacés par le climat et le temps", "Des manuscrits, journaux, cartes et photographies uniques", "Un besoin de diffusion auprès des chercheurs et du public", "Des formats numériques à préserver sur des décennies"],
        "docs": ["Livres", "Journaux", "Manuscrits", "Photographies", "Cartes", "Archives historiques", "Thèses", "Enregistrements sonores", "Films"],
        "features": [("Numérisation patrimoniale", "Scanners de livres et grands formats, manipulation adaptée aux documents fragiles.", "scan"),
                     ("Préservation OAIS", "Formats pérennes et contrôle d'intégrité aujourd'hui ; la migration de formats est prévue.", "layers"),
                     ("Description et recherche", "Métadonnées, thésaurus et recherche plein texte sur les fonds numérisés.", "library"),
                     ("Portail public", "La mise en ligne des fonds autorisés pour les chercheurs et le public est prévue ; elle n'est pas encore livrée.", "globe")],
        "case": ("ARCHIVA Heritage", "Une offre de services dédiée aux institutions patrimoniales : numérisation, description et plan de préservation ; la diffusion en ligne viendra avec le portail public. Pour que la mémoire documentaire africaine reste accessible aux générations futures.", "solutions/preservation-numerique/"),
        "shot": "archiva360-recherche-intelligente.webp",
    },
]


def build():
    add(Page(
        "secteurs", "Secteurs",
        description="Administrations, banques, assurances, santé, éducation, industrie, immobilier, juridique, ONG, patrimoine : ADA adapte ARCHIVA360 aux documents et obligations de chaque secteur.",
        hero=page_hero("Pour les organisations qui ne peuvent pas perdre un document",
                       "Chaque secteur a ses documents, ses obligations et ses contraintes. Nous adaptons ARCHIVA360 et nos services à votre métier.",
                       [("Secteurs", None)], "Secteurs"),
        body=section(cols(*[card(s["name"], s["lead"], s["icon"], f"~/secteurs/{s['slug']}/", "Voir le secteur") for s in SECTORS], n=3))
        + section(intro("Nos marchés prioritaires", "Nous commençons par les organisations qui en ont le plus besoin, en Côte d'Ivoire, puis dans la sous-région.", "Priorités", center=True)
                  + '<div class="wp-block-columns cols-5 gap-sm" style="--cols:5">' + "".join(
                      f'<div class="wp-block-column"><div class="card is-flat"><span class="eyebrow">Priorité {i}</span><h3>{t}</h3><p>{d}</p></div></div>'
                      for i, (t, d) in enumerate([("Grandes entreprises", "Banques, assurances, télécoms, industries, immobilier, transport, énergie."),
                                                   ("Administrations", "Ministères, mairies, agences, établissements publics."),
                                                   ("Éducation", "Universités, écoles, centres de formation."),
                                                   ("Santé", "Cliniques, hôpitaux, laboratoires."),
                                                   ("Patrimoine", "Bibliothèques, musées, centres historiques, archives.")], 1)) + "</div>", "mist"),
        nav="secteurs"))

    for i, s in enumerate(SECTORS):
        others = [x for x in SECTORS if x is not s]
        note = section(notice(s["note"], "warning"), "white", "is-compact") if s.get("note") else ""
        body = (
            section('<div class="wp-block-columns cols-2 gap-lg" style="--cols:2"><div class="wp-block-column">'
                    + intro("Vos enjeux", "", "Le constat") + ul(s["challenges"], "dash")
                    + '</div><div class="wp-block-column">' + intro("Les documents concernés", "", "Documents") + chips(s["docs"])
                    + f'<p class="has-muted-color">Édition recommandée : <strong>ARCHIVA360 {s["edition"]}</strong>. <a href="~/archiva360/offres-et-tarifs/">Voir les offres</a></p>'
                    + "</div></div>")
            + note
            + section(intro("Ce qu'ADA vous apporte", "", "Nos réponses") + cols(*[feature(t, d, ic) for t, d, ic in s["features"]], n=2, cls="gap-lg"), "mist")
            + section(media_text(img(s["shot"], f"ARCHIVA360 pour le secteur {s['short']}", frame=True),
                                 f'<span class="eyebrow">Cas d\'usage</span><h2>{s["case"][0]}</h2><p class="lead">{s["case"][1]}</p>'
                                 f'<a class="more-link" href="~/{s["case"][2]}">En savoir plus {icon("arrow-right")}</a>'))
            + section(cta_band(f"Un projet dans le secteur {s['short'].lower()} ?", "Commençons par un audit documentaire et un projet pilote sur un fonds représentatif.",
                               btn("Demander un audit", "~/contact/?sujet=audit", "white")))
            + section(intro("Autres secteurs", "", "Explorer") + tiles([(f"secteurs/{o['slug']}/", o["short"], o["icon"]) for o in others[:6]]), "mist", "is-compact")
        )
        add(Page(f"secteurs/{s['slug']}", s["name"], body, description=s["lead"],
                 hero=page_hero(s["name"], s["lead"], [("Secteurs", "secteurs/"), (s["short"], None)], "Secteur",
                                buttons(btn("Demander un audit", "~/contact/?sujet=audit", "white"), btn("Voir une démo", "~/archiva360/demo/", "outline"))),
                 nav="secteurs"))

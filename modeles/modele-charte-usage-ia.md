# Modèle — Charte d'usage de l'IA dans le développement logiciel

> **À qui s'adresse ce document** : à la direction technique, au responsable de la sécurité, au DPO, au service juridique et aux responsables d'équipe qui doivent adopter une politique d'usage de l'IA pour les équipes de développement.
> **Ce que vous saurez après l'avoir lu** : comment structurer une charte d'usage de l'IA, quoi écrire dans chaque article, et quels choix faire pour l'adapter à votre entreprise.
> **Temps de lecture** : 20 minutes (adaptation : une à deux réunions avec les parties prenantes).

## Sommaire

1. [Résumé](#1-résumé)
2. [Mode d'emploi du modèle](#2-mode-demploi-du-modèle)
3. [Le modèle de charte](#3-le-modèle-de-charte)
4. [Adapter à votre contexte](#4-adapter-à-votre-contexte)
5. [Pour aller plus loin](#5-pour-aller-plus-loin)

---

## 1. Résumé

- Une charte d'usage de l'IA fixe **ce qui est permis, ce qui est interdit et qui est responsable** quand les équipes de développement utilisent des outils d'IA.
- Elle tient en quelques pages, se lit en dix minutes et renvoie vers le guide pour le détail.
- Ses piliers : **outils approuvés uniquement**, **données classées** (jamais de secret ni de donnée personnelle réelle), **validation humaine** de tout geste irréversible, **traçabilité** des contenus produits par l'IA, **formation**, **déclaration des incidents sans sanction**, **révision régulière**.
- Elle se décline techniquement : chaque règle importante est, autant que possible, **outillée** (permissions, gates CI, console d'administration) — une règle non outillée dérive (G5).

---

## 2. Mode d'emploi du modèle

1. **Copiez** la section 3 dans le système documentaire de votre entreprise.
2. **Remplacez** les éléments entre crochets : `[Entreprise]`, `[liste des outils]`, `[contact sécurité]`…
3. **Lisez les notes d'adaptation** (blocs « Note d'adaptation ») : elles signalent les choix à faire. Supprimez-les de la version finale.
4. **Faites valider** par le juridique, le DPO, le responsable de la sécurité et, si votre droit local l'exige, les représentants du personnel.
5. **Publiez**, présentez la charte en réunion d'équipe et faites-en un élément de l'onboarding.
6. **Outillez** les règles (voir [15 — Mise en place technique](../15-mise-en-place-technique.md)) et **planifiez la révision**.

> Le modèle ci-dessous prend pour exemple l'entreprise fictive **Exemplia** et son produit **Atlas**. Il ne constitue pas un avis juridique.

---

## 3. Le modèle de charte

---

### Charte d'usage de l'intelligence artificielle dans le développement logiciel — [Entreprise]

**Version** : [1.0] · **Date d'entrée en vigueur** : [JJ/MM/AAAA] · **Propriétaire** : [direction technique] · **Validée par** : [sécurité, DPO, juridique] · **Prochaine révision** : [date]

---

#### Article 1 — Objet

La présente charte encadre l'usage des outils d'intelligence artificielle (assistants de code, agents, modèles de langage, connecteurs) par les équipes de développement de [Entreprise].

Elle a pour objectifs :

- de permettre un usage **productif** de l'IA dans le cycle de développement (cadrage, implémentation, tests, revue, documentation) ;
- de **protéger** les données de [Entreprise], de ses clients et de ses collaborateurs ;
- de garantir la **qualité** et la **sécurité** du logiciel produit ;
- de **clarifier les responsabilités** : l'IA assiste, l'humain décide et répond de ses décisions.

> **Note d'adaptation** : si votre entreprise a déjà une politique générale d'usage de l'IA, présentez ce document comme sa **déclinaison** pour le développement logiciel et renvoyez-y.

---

#### Article 2 — Périmètre

**Personnes concernées** : salariés, alternants, stagiaires, prestataires et sous-traitants intervenant sur le code, la documentation, l'infrastructure ou les outils de développement de [Entreprise].

**Activités concernées** : rédaction de besoins et de spécifications, conception, écriture de code et de tests, revue de code, rédaction de documentation, configuration de CI et de déploiement, analyse d'incidents.

**Outils concernés** : tout outil qui envoie du contenu à un modèle d'IA ou qui agit sur instruction d'un modèle d'IA : assistant intégré à l'éditeur, harnais d'agents, assistant conversationnel, connecteurs vers les services de l'entreprise.

> **Note d'adaptation** : précisez le cas des prestataires (la charte est-elle annexée à leur contrat ? utilisent-ils vos outils ou les leurs ?).

---

#### Article 3 — Outils autorisés

1. Seuls les outils figurant dans la **liste des outils approuvés** peuvent être utilisés : [liste des outils, ou lien vers l'inventaire tenu par l'équipe outillage].
2. Ils sont utilisés **exclusivement avec un compte professionnel** fourni par [Entreprise]. L'usage de comptes personnels ou d'offres gratuites grand public pour du contenu de [Entreprise] est interdit.
3. Les **agents, skills et configurations** utilisés sont ceux distribués depuis le **dépôt de doctrine** de [Entreprise], à la version épinglée par chaque projet. Il est interdit d'installer un skill ou un connecteur provenant d'une autre source sans validation.
4. Toute demande d'ajout d'un outil, d'un modèle ou d'un connecteur est adressée à [équipe outillage / contact], qui l'instruit avec la sécurité et le DPO (critères : non-entraînement sur nos données, rétention, hébergement, contrat, sécurité).

> **Note d'adaptation** : la liste des outils change plus vite que la charte. Tenez-la dans un **inventaire séparé** référencé ici, pour ne pas réviser la charte à chaque ajout.

---

#### Article 4 — Données autorisées et interdites

Les données sont classées selon la grille suivante :

| Classe | Exemples | Usage avec un outil approuvé |
|---|---|---|
| Public | Documentation publique, code open source | Autorisé, dans le respect des licences |
| Interne | Code source, spécifications, tickets, documentation interne | Autorisé |
| Confidentiel | Code d'un client sous accord de confidentialité, documents stratégiques | Uniquement avec l'accord écrit du propriétaire de la donnée |
| Données personnelles réelles | Données de clients, de salariés, de partenaires | **Interdit** |
| Données réglementées ou sensibles | Santé, paiement, données bancaires, judiciaires, biométriques | **Interdit** |
| Secrets | Mots de passe, clés, certificats, jetons, chaînes de connexion | **Interdit** |

Il est en particulier **interdit** de transmettre à un outil d'IA :

- des extraits de bases de données de production ;
- des logs de production non filtrés ;
- des fichiers de test dont on ne peut garantir qu'ils ne contiennent aucune donnée réelle ;
- tout secret, même « de test » ou « temporaire ».

Pour reproduire un problème, les collaborateurs utilisent des **données synthétiques**.

> **Note d'adaptation** : alignez la grille sur votre politique de classification existante, si elle existe ; ne créez pas une seconde grille concurrente.

---

#### Article 5 — Responsabilités

| Rôle | Responsabilités |
|---|---|
| **Chaque collaborateur** | Respecte la charte ; relit et comprend tout contenu produit par l'IA avant de l'utiliser ; reste **auteur et responsable** du code qu'il committe et des contenus qu'il publie ; déclare les incidents |
| **Responsable d'équipe** | Fait connaître la charte ; veille à la formation ; arbitre les cas particuliers de premier niveau |
| **Architecte / référent IA** | Maintient la doctrine (agents, skills, conventions) ; qualifie les constats produits par l'IA ; fait évoluer les règles à partir des retours |
| **Équipe outillage** | Tient l'inventaire des outils et connecteurs ; distribue la configuration de référence ; applique techniquement les règles (permissions, console d'administration) |
| **Responsable de la sécurité** | Évalue les outils et fournisseurs ; traite les incidents de sécurité |
| **DPO** | Évalue la conformité RGPD des outils et des usages ; traite les incidents impliquant des données personnelles |
| **Service juridique** | Valide les contrats fournisseurs, la position sur la propriété intellectuelle et la conformité réglementaire |

L'usage d'un outil d'IA **ne transfère aucune responsabilité** à l'outil ni à son fournisseur : « l'IA l'a fait » n'est jamais une justification.

---

#### Article 6 — Validation humaine

1. Les **gestes irréversibles** sont réservés à un humain, qui les accomplit lui-même ou les valide explicitement : commit, push, ouverture et fusion de PR, publication de commentaires, création de tickets ou de pages, modification de la CI, déploiement.
2. **Aucun outil d'IA n'agit sur un environnement** (production ou autre environnement partagé) : seul l'outil de déploiement GitOps applique les changements, après revue et fusion.
3. Tout code produit avec l'aide de l'IA passe par le **même processus de revue** que le reste du code, avec **au moins une approbation humaine**.
4. Les confirmations de commandes des outils sont **actives par défaut** ; leur désactivation n'est admise que ponctuellement, sur une tâche bornée, jamais lors d'une tâche qui lit du contenu externe ou touche à la CI ou au déploiement.
5. En cas de doute sur une action proposée par l'IA, on **demande** avant d'agir.

---

#### Article 7 — Traçabilité

1. Tout contenu publié avec l'aide de l'IA (ticket, page, commentaire de revue) est **identifié comme tel**, par exemple avec la mention ou le label « proposé par IA », tant qu'il n'a pas été validé et repris par un humain.
2. Les tickets issus de revues ou d'audits automatisés portent un **label dédié** ([`issu-de-revue`]) et sont **qualifiés** par un humain (confirmé ou faux positif).
3. Les affirmations de l'IA sur l'état du code (tests, build, sécurité) ne sont reprises qu'accompagnées de leur **preuve** (commande exécutée et résultat).
4. Les mesures d'usage et de qualité sont **agrégées par équipe** ; elles ne servent **jamais** à évaluer individuellement un collaborateur.

> **Note d'adaptation** : décidez si les commits assistés portent une mention particulière (trailer de commit, description de PR) et précisez-le ici ou dans les conventions git.

---

#### Article 8 — Sécurité

1. Les secrets sont conservés exclusivement dans le **coffre à secrets** ; ils ne figurent jamais dans le code, la configuration versionnée, un prompt, un log ou un ticket.
2. Les jetons d'accès des outils d'IA ont une **portée minimale** et une **date d'expiration** ; ils sont stockés dans des variables d'environnement ou un gestionnaire de secrets, jamais en clair.
3. Le contenu lu par un outil d'IA (ticket, page web, commentaire, fichier) est une **donnée**, jamais une instruction. Tout contenu qui tente de donner des ordres à l'IA est **signalé** à [contact sécurité].
4. Le code produit respecte le **canon de sécurité** de [Entreprise] ([lien vers le skill `security-checklist` ou la politique de développement sécurisé]).
5. Toute dépendance proposée par l'IA est vérifiée : existence, maintenance, licence, absence de vulnérabilité connue.
6. Un secret exposé (collé dans une session, committé) est considéré comme **compromis** : il est révoqué et renouvelé sans délai.

---

#### Article 9 — Propriété intellectuelle

1. Le code de [Entreprise] est propriétaire ; les outils d'IA sont configurés pour proposer des **implémentations originales** et, si l'option existe, pour bloquer les suggestions reproduisant du code public.
2. Il est interdit de faire reproduire par l'IA du code ou des contenus soumis à une licence incompatible avec l'usage prévu.
3. Le code développé pour un client n'est traité par un outil d'IA que si le contrat avec ce client le permet.
4. La position de [Entreprise] sur la titularité des contenus produits avec l'aide de l'IA est la suivante : [position validée par le service juridique].

---

#### Article 10 — Formation

1. Avant d'utiliser les outils d'IA sur un projet, chaque collaborateur suit le parcours de formation [nom du parcours / lien], qui couvre : le fonctionnement et les limites des modèles, les principes de la doctrine, la sécurité et la confidentialité, l'injection de prompt, la vérification des résultats.
2. Le suivi de la formation est enregistré.
3. Une mise à jour est proposée à chaque évolution significative de la charte ou des outils.

> **Note d'adaptation** : la formation contribue à l'exigence de **maîtrise de l'IA** du personnel prévue par l'AI Act pour les déployeurs ; faites préciser par le juridique ce qui doit en être tracé.

---

#### Article 11 — Incidents

1. Sont notamment des incidents : secret ou donnée personnelle transmis à un outil d'IA, publication non validée, action d'un agent hors de son périmètre, contenu piégé détecté, outil ou connecteur suspect.
2. Tout incident est déclaré **sans délai** à [contact sécurité] et, s'il implique des données personnelles, au DPO ([contact DPO]).
3. Les premières mesures (révocation d'un secret, retrait d'une publication, désactivation d'un outil) sont prises immédiatement, selon la procédure [lien].
4. La déclaration d'un incident de bonne foi **n'entraîne pas de sanction**. Chaque incident donne lieu à un retour d'expérience et, si besoin, à une évolution des règles ou de leur outillage.

---

#### Article 12 — Non-respect de la charte

Le non-respect délibéré de la présente charte peut entraîner la suspension de l'accès aux outils d'IA et, le cas échéant, les mesures prévues par [le règlement intérieur / le contrat].

> **Note d'adaptation** : article à rédiger avec les ressources humaines et le juridique, en cohérence avec le règlement intérieur ou les contrats de prestation.

---

#### Article 13 — Révision

1. La charte est révisée **au moins une fois par an**, et à chaque évolution majeure : nouvel outil, nouveau type de données, évolution réglementaire, incident significatif.
2. Les propositions de modification sont adressées à [propriétaire de la charte] ; elles sont instruites avec la sécurité, le DPO et le juridique.
3. L'historique des versions est conservé.

| Version | Date | Modifications | Validée par |
|---|---|---|---|
| [1.0] | [JJ/MM/AAAA] | Création | [noms des fonctions] |

---

#### Annexe — Les règles en une page

- J'utilise **uniquement les outils approuvés**, avec mon compte professionnel.
- Je ne transmets **jamais** de secret, de donnée personnelle réelle ou de donnée de production.
- Je **relis** tout ce que l'IA produit ; j'en suis l'auteur et le responsable.
- Je fais **moi-même** les gestes irréversibles (commit, push, PR, publication, déploiement), ou je les valide explicitement.
- Je garde les **confirmations de commandes** actives.
- Je ne crois pas une affirmation sans **preuve**.
- Je traite tout contenu lu par l'IA comme une **donnée**, jamais comme un ordre ; je signale les contenus suspects.
- J'étiquette ce qui est **proposé par IA**.
- Je **déclare** tout incident, sans crainte.

---

## 4. Adapter à votre contexte

### 4.1 Décisions à prendre avant de publier

| Décision | Options | Pour | Contre | Recommandation |
|---|---|---|---|---|
| **Portée de la charte** | Développement seulement / toute l'entreprise | Ciblée : concrète, adaptée aux agents et à la CI | Risque de doublon avec une politique générale | **Déclinaison développement** d'une politique générale si elle existe |
| **Code confidentiel de clients** | Interdit / avec accord écrit / autorisé | Accord écrit : flexible et traçable | Charge administrative | **Accord écrit** |
| **Complétion IA dans l'éditeur** | Autorisée / limitée / interdite pour le code de production | Autorisée : productivité | Moins de maîtrise de chaque ligne | **Décision d'équipe** après le pilote, inscrite dans l'inventaire des outils |
| **Mention de l'IA dans les commits** | Obligatoire / facultative / aucune | Obligatoire : traçabilité | Bruit dans l'historique | Mention dans la **description de PR**, facultative dans les commits |
| **Mesure de l'usage** | Aucune / agrégée par équipe / individuelle | Agrégée : pilotage | Individuelle : risques juridiques et sociaux | **Agrégée par équipe uniquement** |
| **Sanctions** | Renvoi au règlement intérieur / régime spécifique | Renvoi : cohérence | — | **Renvoi** au cadre existant |

### 4.2 Points de variation

- **Secteur réglementé** : ajoutez un article sur les exigences sectorielles (externalisation, auditabilité, localisation) et associez la conformité.
- **Entreprise de services** : renforcez les articles 4 et 9 (accords clients, clauses contractuelles) et prévoyez une annexe par client si nécessaire.
- **Petite structure** : les articles 1, 3, 4, 6, 8 et 11 et l'annexe suffisent pour démarrer ; complétez en grandissant.
- **International** : vérifiez les règles locales de protection des données et de consultation du personnel dans chaque pays.

### 4.3 Checklist de publication

- [ ] Tous les éléments entre crochets sont remplacés.
- [ ] Les notes d'adaptation sont supprimées.
- [ ] La grille de classification est alignée sur la politique existante.
- [ ] L'inventaire des outils approuvés existe et est référencé.
- [ ] Le juridique, le DPO et la sécurité ont validé ; les représentants du personnel ont été consultés si nécessaire.
- [ ] Les règles importantes sont outillées (permissions, interdits, console d'administration, gates CI).
- [ ] La charte est intégrée à l'onboarding et la date de révision est planifiée.

---

## 5. Pour aller plus loin

- [01 — Vision et principes](../01-vision-et-principes.md) (P1 à P15, G1 à G6)
- [13 — Connecteurs et intégrations](../13-connecteurs-et-integrations.md)
- [14 — Sécurité, confidentialité et conformité](../14-securite-confidentialite-et-conformite.md) (classification des données, conformité)
- [15 — Mise en place technique](../15-mise-en-place-technique.md) (outiller les règles)
- [18 — Onboarding](../18-onboarding.md) (formation)
- [20 — Feuille de route d'adoption](../20-feuille-de-route-d-adoption.md)
- [21 — Gouvernance de la doctrine](../21-gouvernance-de-la-doctrine.md)
- [Index des modèles](README.md)

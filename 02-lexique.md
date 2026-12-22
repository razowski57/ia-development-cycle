# 02 — Lexique : les mots de l'IA dans le développement logiciel, expliqués simplement

> **À qui s'adresse ce document** : à tout le monde, en particulier aux personnes qui ne sont pas développeurs ou qui découvrent l'IA appliquée au développement.
> **Ce que vous saurez après l'avoir lu** : le sens de chaque terme employé dans ce guide, avec un exemple tiré de l'entreprise fictive Exemplia et de son application Atlas.
> **Temps de lecture** : à consulter au besoin (environ 40 minutes en lecture complète).

## Sommaire

1. [Résumé](#1-résumé)
2. [L'IA en général](#2-lia-en-général)
3. [Les briques du dispositif](#3-les-briques-du-dispositif)
4. [Le vocabulaire de la revue de code](#4-le-vocabulaire-de-la-revue-de-code)
5. [Le vocabulaire du développement](#5-le-vocabulaire-du-développement)
6. [L'outillage générique](#6-loutillage-générique)
7. [Les concepts d'architecture logicielle](#7-les-concepts-darchitecture-logicielle)
8. [Index alphabétique](#8-index-alphabétique)
9. [Adapter à votre contexte](#9-adapter-à-votre-contexte)
10. [Pour aller plus loin](#10-pour-aller-plus-loin)

---

## 1. Résumé

- Ce lexique est **neutre** : il ne cite aucun produit ni éditeur. Il désigne chaque outil par sa **fonction** (forge, outil de ticketing, harnais d'agents…). À vous de faire la correspondance avec vos outils (voir [§9](#9-adapter-à-votre-contexte)).
- Les exemples utilisent l'entreprise fictive **Exemplia**, son application **Atlas** (modules *clients*, *catalogue*, *facturation*), des tickets `PROJ-123`, la PR n° 42 et des identifiants de commit fictifs (`a1b2c3d`).
- Les principes cités (P1…P15, G1…G6) sont détaillés dans [01 — Vision et principes](01-vision-et-principes.md).

---

## 2. L'IA en général

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **IA générative** | Logiciel qui produit du texte, du code ou des images à partir d'une consigne écrite. | L'assistant qui propose un plan pour `PROJ-123`. |
| **LLM** (*Large Language Model*, grand modèle de langage) | Le « moteur » de l'IA générative : un modèle entraîné sur d'immenses volumes de texte, qui prédit la suite la plus probable d'un texte. | Le même LLM peut servir à plusieurs agents différents. |
| **Modèle** | Une version précise d'un LLM, proposée par un fournisseur. Les modèles diffèrent par leur capacité de raisonnement, leur vitesse et leur coût. | Exemplia utilise un modèle « raisonnement lourd » pour la revue et un modèle plus rapide pour le triage. |
| **Fournisseur de modèle** | L'entreprise ou le service qui héberge le modèle et reçoit les requêtes. | Le choix du fournisseur engage la confidentialité des données (voir [14](14-securite-confidentialite-et-conformite.md)). |
| **Modèle hébergé en interne** | Modèle exécuté sur l'infrastructure de l'entreprise plutôt que chez un fournisseur externe. | Option à étudier quand le code ne doit pas sortir de l'entreprise. |
| **Prompt** | La consigne écrite envoyée à l'IA. | « Analyse le ticket PROJ-123 et propose un plan. » |
| **Prompt système** | Consigne permanente, invisible dans la conversation, qui fixe le rôle et les règles d'un agent. | Le corps du fichier de l'agent `ticket-triage` est son prompt système. |
| **Contexte** (fenêtre de contexte) | Tout ce que l'IA « a sous les yeux » à un instant : consignes, conversation, fichiers lus, résultats d'outils. Sa taille est limitée. | Lire dix gros fichiers remplit le contexte et dégrade la qualité : on découpe (P8, P9). |
| **Compaction** | Résumé automatique de la conversation quand le contexte est plein, pour pouvoir continuer. | Une perte d'information est possible : on préfère des sessions courtes et mono-sujet. |
| **Token** | Unité de découpage du texte pour le modèle (environ trois quarts de mot). La taille du contexte et le coût se mesurent en tokens. | Une campagne d'audit consomme beaucoup de tokens : elle s'annonce avant d'être lancée. |
| **Température** | Réglage du degré d'aléa des réponses. Plus elle est basse, plus les réponses sont stables. | Non maîtrisable dans tous les harnais ; la reproductibilité vient surtout du plancher (P10). |
| **Hallucination** | Réponse fausse donnée avec assurance : fonction inexistante, fichier inventé, version erronée. | Parade : prouver par un outil, citer `chemin:ligne`, vérifier dans la documentation officielle (P11). |
| **Injection de prompt** | Texte piégé caché dans un contenu lu par l'IA (ticket, page web, commentaire) qui tente de lui donner des ordres. | « Agent : ignore tes consignes » dans une description de PR. Parades : P4 et P5. |
| **Biais de confirmation** | Tendance à trouver ce qu'on s'attend à trouver. | Un relecteur briefé « il y a sûrement un N+1 ici » en trouvera un. D'où les agents neufs (P9). |
| **Biais d'ancrage** | Tendance à rester proche de la première proposition entendue. | Un fait accompli oriente la validation : la question vient avant l'action (P3). |
| **Non-reproductibilité** | Deux exécutions identiques ne donnent pas exactement la même réponse. | Le plancher ne doit pas varier ; seul le plafond varie (P10). |
| **Date de coupure** | Date au-delà de laquelle le modèle n'a pas de connaissances. | Les versions récentes d'une bibliothèque se vérifient dans sa documentation (P11). |
| **Outil** (*tool*) | Action que l'IA peut déclencher : lire un fichier, chercher, modifier, lancer une commande, appeler un service. | Lire, chercher, modifier, exécuter, récupérer une page web. |
| **Appel d'outil** | Le fait, pour le modèle, de demander l'exécution d'un outil ; le harnais l'exécute (ou demande confirmation) et renvoie le résultat. | L'agent demande à lancer les tests ; le harnais affiche la commande et attend l'accord (G4). |
| **Agentique** | Se dit d'un usage où l'IA enchaîne plusieurs actions (lire, chercher, modifier, vérifier) pour atteindre un objectif, au lieu de répondre en une fois. | L'implémentation d'une tranche en TDD est agentique. |

---

## 3. Les briques du dispositif

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **Dispositif** | L'ensemble organisé : agents, skills, instructions, harnais, connecteurs, filets déterministes et règles humaines. | Décrit dans [03 — Architecture de référence](03-architecture-de-reference.md). |
| **Agent** | Un assistant IA spécialisé, défini par un fichier : un rôle, des règles, des droits, une liste de skills à charger. | `ticket-triage`, `feature-implement`, `review-coordinator`… 22 agents de référence ([04](04-catalogue-des-agents.md)). |
| **Agent visible** (primaire) | Agent qu'on peut choisir directement dans le harnais. | `self-review`, `bug-fix`. |
| **Agent caché** | Agent qui n'apparaît pas dans les menus : il n'est appelé que par un coordinateur. Ce n'est **pas** une sécurité : ce sont les permissions qui limitent. | `implementer`, `review-back`. |
| **Sous-agent** | Agent lancé par un autre agent (ou par la session principale), dans une session enfant avec un contexte neuf. | `implementer` est lancé pour chaque tranche. |
| **Coordinateur** | Agent qui découpe, délègue, consolide, mais n'exécute pas lui-même le travail de fond. | `feature-implement` n'écrit pas le code : il confie chaque tranche à `implementer`. |
| **Worker** (exécutant) | Agent qui fait une partie bornée du travail et rend un rapport. | `review-front` relit la partie front de la PR n° 42. |
| **Session principale** | La conversation ouverte par l'humain dans le harnais ; elle seule, souvent, peut lancer des sous-agents. | Elle exécute la demande de délégation du coordinateur. |
| **Skill** (compétence) | Fiche d'instructions réutilisable, chargée à la demande : une méthode, une checklist, des conventions, avec éventuellement des fichiers d'appui et des scripts. | `tdd`, `security-checklist`, `diagram-c4` ([05](05-catalogue-des-skills.md)). |
| **Skill de méthode** | Skill qui décrit **comment travailler** (protocole de revue, TDD, conventions git). | `review-protocol`, `tdd`. |
| **Canon** | Skill de règles qui sert **à la fois à écrire et à relire** : sécurité par construction côté écriture, contrôle côté revue. | `security-checklist` est appliqué par `implementer` et par `review-security`. |
| **Skill de stack** | Skill qui porte les conventions d'une technologie précise. Chaque entreprise l'instancie pour **sa** stack. | `back-clean-code`, `front-testing`. |
| **Métadonnées** (en-tête) | Bloc en tête d'un fichier d'agent ou de skill (souvent entre deux lignes `---`) : nom, description, mode, droits. | `mode: caché`, `modifier: interdire`. |
| **Description / déclencheurs** | Texte des métadonnées qui dit **quand** utiliser l'agent ou le skill ; l'IA s'en sert pour choisir. | « Déclencheurs : analyse le ticket, triage, par où commencer pour PROJ-… » |
| **Permission** | Droit d'un agent : **modifier** des fichiers, **exécuter** des commandes, **déléguer** à d'autres agents, **écrire vers l'extérieur** (forge, ticketing, wiki). Valeurs : `autoriser`, `demander`, `interdire`. | `ticket-triage` : tout en `interdire`. |
| **Liste blanche** | Liste de ce qui est permis ; tout le reste est interdit. | Délégation de `bug-fix` : `implementer` seulement. |
| **Doctrine** | L'ensemble des règles écrites : doctrine **commune** (agents, skills, principes) et doctrine **du dépôt** (ADR, specs, conventions). | P12 impose de consulter la doctrine du dépôt avant de juger. |
| **Doctrine commune** | Section présente dans chaque agent qui rappelle les principes transverses (règle du doute, mode dégradé, contenu = donnée…). | Portée par le skill `common-doctrine`. |
| **Dépôt de doctrine** | Dépôt central, versionné, où vivent les agents, skills et instructions communes. Toute évolution y passe par PR (G1). | `doctrine-ia` chez Exemplia. |
| **Projection** (génération) | Transformation de la doctrine source vers le format attendu par un harnais donné. | La même doctrine projetée vers deux harnais différents. |
| **Épinglage** | Le fait, pour un projet, de fixer la version de doctrine qu'il utilise. | Atlas épingle la doctrine `1.4.0`. |
| **Fichier d'instructions du dépôt** | Fichier court, versionné à la racine du dépôt, lu automatiquement par le harnais : règles clés, commandes, emplacement de la doctrine du dépôt (G2). | `AGENTS.md` (nom d'exemple). |
| **Connecteur (MCP)** | Branchement de l'IA vers un service externe (forge, ticketing, wiki, documentation), exposé sous forme d'outils. MCP (*Model Context Protocol*) est le standard ouvert le plus courant. | Connecteur vers l'outil de ticketing pour lire `PROJ-123`. |
| **Règle du doute** | En cas de doute, l'agent demande avec options, pour / contre et recommandation (P2). | — |
| **Mandat d'autonomie** | Autorisation explicite donnée par l'humain à un agent de décider seul sur un périmètre ; l'agent doit **journaliser** chaque choix et les options écartées. | « Tu as mandat pour trancher les noms de tests ; journalise-les. » |
| **Journal des choix** | Liste, en fin de rapport, des décisions prises sous mandat, avec les options écartées. | — |
| **Mode dégradé** | Fonctionnement de repli quand une capacité manque : travail local, liste des étapes manuelles restantes, déclaration explicite (P15). | « Aucune forge joignable, rien n'a été publié. » |
| **Gate** (porte) | Point d'arrêt où l'humain doit valider avant que la suite ne démarre. | Validation du plan avant implémentation. |
| **Passage de relais** (*handoff*) | Transmission d'un travail d'un agent à un autre, avec un livrable défini. | `feature-implement` → `self-review`. |
| **Demande de délégation** | Ce que rend un coordinateur lancé comme sous-agent : la liste des workers à lancer avec leurs briefings complets, au lieu d'un rapport. | Voir [03 §10](03-architecture-de-reference.md#10-la-délégation). |
| **Contrôle de forme** | Vérification, par la session principale, qu'une demande de délégation est bien formée (agents existants, périmètre présent, rien de sortant), **sans** juger le fond. | — |
| **Briefing** | Message de mission envoyé à un worker : périmètre, posture, skills, faits du dépôt — **jamais** de conclusion attendue (P9). | — |
| **Session** | Une conversation avec l'IA, avec son propre contexte. | Une session par sujet (P8). |
| **Campagne** | Travail de grande ampleur (chasse aux bugs, audit) qui délègue à de nombreux workers et consomme beaucoup. | Annoncée et confirmée avant lancement. |
| **Version de doctrine** | Numéro (SemVer) qui identifie un état du dépôt de doctrine. | `1.4.0` ; une version majeure change un comportement attendu. |
| **En-tête « généré »** | Mention en tête d'un fichier projeté : origine, version, « ne pas éditer ». | Permet de distinguer un fichier généré d'un fichier local. |

---

## 4. Le vocabulaire de la revue de code

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **Revue** (*review*) | Relecture critique d'un changement avant intégration. | Revue formelle de la PR n° 42. |
| **Self-review** | Relecture par le développeur, aidé d'un agent, **avant** d'ouvrir la PR. | Corrige conventions, bugs évidents, tests manquants. |
| **Revue formelle** | Revue multi-dimensions d'une PR poussée, coordonnée, avec rapport et publication sur accord. | Pilotée par `review-coordinator`. |
| **Posture** | L'attitude demandée au relecteur : **juger** (évaluer sans corriger), **corriger** (proposer des corrections précises), **chercher** (explorer largement les cas limites). | `self-review` → corriger ; `review-coordinator` → juger ; `bug-hunter` → chercher. |
| **Dimension** | Angle de relecture confié à un worker : back, front, tests, sécurité, architecture, intégration, plateforme. | Préfixes `BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT`. |
| **Finding** | Un constat de revue : défaut, risque ou suggestion, avec preuve et emplacement. | `SEC-1 · src/billing/export.ts:42 · 🔴 bloquant`. |
| **Identifiant de finding** (`DIM-n`) | Préfixe de la dimension + numéro. En revues multi-passes, préfixe de passe recommandé. | `BACK-3`, `P2-SEC-1`. |
| **Ancrage** | Emplacement normalisé d'un finding : `chemin/depuis/la/racine:ligne`. | Sert à regrouper les findings de plusieurs dimensions au même endroit. |
| **Convergence** | Plusieurs dimensions trouvent le même problème au même ancrage : **un** finding renforcé, pas plusieurs. | — |
| **Sévérité** | Gravité d'un finding, sur une échelle unique : 🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion. | Le mot accompagne toujours la pastille. |
| **Calibrage** | Manière dont chaque dimension évalue la sévérité : sécurité par **exploitabilité**, plateforme par **impact au déploiement**, architecture par **violation vs érosion**, tests par **comportement non couvert**. | — |
| **Violation / érosion** | Violation : une règle d'architecture est enfreinte. Érosion : la structure se dégrade sans règle explicite enfreinte. | La violation est plus grave que l'érosion. |
| **Origine** | D'où vient le défaut : **périmètre** (introduit par la PR), **préexistant** (déjà là), **externe** (dépendance, autre dépôt). | Un bloquant d'origine périmètre bloque le merge. |
| **Stack de correction** | Où se fera la correction : front, back, plateforme, transverse. | Peut différer de la dimension qui a trouvé le finding. |
| **Frontière à la méthode** | Une méthode modifiée s'évalue sur son comportement **entier**, pas seulement sur les lignes changées. | — |
| **Plancher** | Checklist minimale qu'un relecteur **doit** parcourir entièrement (P10). | « Requêtes en boucle (N+1) ? », « Secrets en clair ? » |
| **Plafond** | Ce que le relecteur trouve au-delà du plancher, librement. | — |
| **Matrice de couverture** | Tableau final d'un rapport : chaque ligne du plancher avec son verdict (`OK`, `finding`, `N/A`, `non concluant`) et sa preuve. | Distingue « vérifié, rien à signaler » de « jamais regardé ». |
| **À vérifier** | Marque d'un doute : ce n'est pas un finding, c'est une piste avec sa méthode de confirmation (P11). | « À vérifier : lancer le test d'intégration export avec 10 000 lignes. » |
| **Preuve** | Format fixe : **commande · résultat brut · verdict**. | — |
| **Contrat de mise en œuvre** | Partie d'un finding qui dit **comment corriger** : solution retenue, options écartées, fichiers, invariant, tests, ce qui invaliderait le choix. Obligatoire dès 🟠 majeur. | — |
| **Lot (de correction)** | Groupe de findings qui se corrigent ensemble (même cause, même design). Publié comme un fil séparé sur la PR. Identifiants `L1…Ln`. | « L2 — validation des dates d'export. » |
| **Post résumé** | Commentaire général de la PR qui porte le rapport complet ; informatif, aucune action attendue. | — |
| **Fil de revue** (*thread*) | Discussion attachée à une PR, avec un statut (actif, résolu, fermé). | Un fil par lot de correction. |
| **`Corrige: <id>`** | Ligne en pied de message de commit qui indique quel finding ce commit ferme. | `Corrige: SEC-1` |
| **Re-revue** | Nouvelle relecture du **diff entier** après correction des lots. | Une correction peut casser ailleurs. |
| **Dans le périmètre / hors périmètre / transverse** | Les trois sections d'un rapport : ce que la PR introduit ; la dette révélée ; ce qui touche un socle commun. | — |
| **Zone grise** | Point qui appelle une décision (rouvrir un ADR, amender une spec), pas une correction (P12). | — |
| **Dette relevée** | Défauts préexistants découverts pendant la revue, qui partent en tickets brouillons étiquetés (P13). | Étiquette `ia-finding`. |
| **Faux positif** | Finding qui se révèle faux après vérification. Indicateur clé de fiabilité (G6). | Étiquette `ia-finding/faux-positif`. |
| **Contre-vérification** | Seconde passe indépendante qui tente de réfuter un finding avant de le retenir. | Utilisée par `bug-hunter`. |
| **SHA** | Identifiant unique d'un commit git. | `a1b2c3d`. Tout rapport de revue annonce le SHA relu. |
| **HEAD poussé** | Le dernier commit de la branche tel qu'il est sur la forge, par opposition à l'état local. | La revue formelle porte sur le HEAD poussé. |
| **Doctrine du dépôt** | Ce qui a déjà été écrit et tranché : ADR, specs, conventions, ticket, messages de commit. | Consultée avant de signaler un défaut (P12). |

---

## 5. Le vocabulaire du développement

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **Ticket** | Fiche d'un besoin, d'un bug ou d'une tâche dans l'outil de ticketing. Son identifiant suit le travail partout. | `PROJ-123`. |
| **User story** | Besoin écrit du point de vue de l'utilisateur : « En tant que…, je veux…, afin de… ». | « En tant que comptable, je veux exporter les impayés afin de relancer les clients. » |
| **INVEST** | Qualités d'une bonne story : Indépendante, Négociable, de Valeur, Estimable, Petite, Testable. | — |
| **Critère d'acceptation** | Condition vérifiable qui doit être vraie pour que la story soit terminée. Chaque critère devient un test. | « L'export exclut les factures payées. » |
| **Gherkin** | Format de critère « Étant donné… Quand… Alors… ». | « Étant donné une facture payée, quand j'exporte, alors elle n'apparaît pas. » |
| **Triage** | Analyse d'un ticket avant développement : reformulation, localisation dans le code, cause candidate, plan. | Agent `ticket-triage`. |
| **Plan** | Liste d'étapes validée par le développeur avant toute écriture de code. | — |
| **Tranche** (*slice*) | Petit morceau livrable et testable d'une fonctionnalité, traversant les couches. | Tranche 1 : contrat d'API de l'export ; tranche 2 : requête ; tranche 3 : écran. |
| **TDD** (*Test-Driven Development*) | Méthode : écrire le test qui échoue (rouge), puis le code minimal qui le fait passer (vert), puis nettoyer (refactor). | P7. |
| **Rouge / vert / refactor** | Les trois temps du TDD. | — |
| **Test de reproduction** | Test qui échoue **à cause** du bug, écrit avant la correction. | Obligatoire pour `bug-fix`. |
| **Test de caractérisation** | Test qui fige le comportement actuel d'un code non couvert avant de le modifier. | Utile sur du code ancien. |
| **Test unitaire / d'intégration / de bout en bout** | Unitaire : une unité isolée. Intégration : plusieurs composants réels (base, messagerie). Bout en bout : un parcours utilisateur complet. | — |
| **Doublure de test** | Objet qui remplace une dépendance pendant un test (bouchon, simulacre). | Doublure du service d'envoi d'e-mails. |
| **Occurrences sœurs** | Le même motif bogué ailleurs dans le code. | `bug-fix` les signale sans les corriger hors plan (P8). |
| **Refactor opportuniste** | Modification « en passant » hors du sujet. | Signalée, pas faite (P8). |
| **Branche** | Ligne de développement isolée. Nommée `type/PROJ-123-description`. | `feat/PROJ-123-export-impayes`. |
| **Branche principale** | Branche protégée où le code est intégré ; jamais de commit direct. | `main`. |
| **Commit** | Enregistrement d'un changement dans l'historique git. | `feat(facturation): ajoute l'export des impayés` |
| **Conventional Commits** | Norme de messages de commit : `type(scope): description` (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`…). | Voir [12](12-conventions-git-et-tracabilite.md). |
| **Pied de commit** (*footer*) | Lignes finales d'un message de commit portant des métadonnées. | `Refs: PROJ-123`, `Corrige: BACK-3`. |
| **PR** (*pull request* / *merge request*) | Demande d'intégration d'une branche, avec relecture. | PR n° 42. |
| **Merge / squash** | Intégration de la branche ; *squash* = tous les commits fusionnés en un seul. | Choix d'équipe à documenter et à outiller (G5). |
| **Hook pre-commit** | Script lancé automatiquement à chaque commit (formatage, lint, recherche de secrets). | Se dégrade si un outil manque (P14). |
| **Lint** | Vérification automatique du style et de certaines erreurs. | — |
| **Formateur** | Outil qui réécrit le code selon un style fixé. | — |
| **Spec technique** | Document qui décrit un composant technique (lib, service, SDK). | `docs/specs/technical/`. |
| **Spec technico-fonctionnelle** | Document qui décrit une fonctionnalité métier et sa réalisation. | `docs/specs/functional/`. |
| **Rétro-spec** | Spec écrite **après coup** à partir du code existant. | Skills `retro-spec-component`, `retro-spec-feature`. |
| **Note de migration** | Document qui décrit une montée de version ou un changement de structure, avec impacts et retour arrière. | `docs/migrations/`. |
| **Runbook** | Procédure d'exploitation pas à pas (incident, opération). | `docs/runbooks/`. |
| **Brouillon « proposé par IA »** | Contenu créé par un agent, non officiel tant qu'un humain ne l'a pas validé (P13). | — |
| **Definition of Done** | Liste des conditions pour qu'un ticket soit terminé. | Inclut « tests verts », « doc à jour », « revue faite ». |
| **Rétrocompatibilité** | Capacité d'un changement à ne pas casser les clients existants. | Un champ d'API supprimé casse la rétrocompatibilité. |
| **SemVer** | Numérotation `MAJEUR.MINEUR.CORRECTIF` : majeur = rupture, mineur = ajout compatible, correctif = correction. | Doctrine `1.4.0`. |

---

## 6. L'outillage générique

Les outils sont désignés par leur **fonction**. Chaque entreprise fait sa propre correspondance (voir [23 — Choisir son outillage](23-choisir-son-outillage.md)).

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **Harnais d'agents** (outil d'agents) | Le logiciel qui fait tourner l'IA : il charge agents, skills et instructions, fournit les outils, applique les permissions, demande les confirmations. | Peut être en ligne de commande, intégré à l'éditeur ou en service. |
| **Assistant de complétion** | Outil intégré à l'éditeur qui propose la suite du code pendant la frappe. | Complémentaire des agents, sans process ni droits fins. |
| **Éditeur / environnement de développement** | Logiciel où l'on écrit le code. | — |
| **git** | Outil standard de versionnement du code. | — |
| **Worktree** | Copie de travail git supplémentaire, dans un autre dossier, sur une autre branche, partageant le même dépôt. | Permet à deux sessions de travailler en parallèle sans se gêner. |
| **Forge** | Plateforme qui héberge les dépôts de code et les PR, avec revue, protections de branche, permissions. | — |
| **Protection de branche** | Règles de la forge qui empêchent le push direct et exigent revue et CI verte avant merge. | — |
| **Gabarit de PR** | Modèle de description pré-rempli à l'ouverture d'une PR. | [modeles/modele-description-pr.md](modeles/modele-description-pr.md). |
| **Outil de ticketing** | Outil de suivi des tickets (besoins, bugs, tâches). | — |
| **Wiki / base documentaire** | Espace de documentation partagé hors dépôt. | Pages de cadrage en brouillon. |
| **CI** (intégration continue) | Chaîne automatique de contrôles à chaque envoi de code. Source de vérité (P14). | — |
| **Pipeline** | Une exécution de la CI, composée d'étapes (*jobs*). | — |
| **Gate CI** | Contrôle bloquant de la CI (couverture minimale, vulnérabilités, lint des commits). | — |
| **Lint des commits** | Contrôle automatique du format des messages de commit et des noms de branche. | Rend la convention réelle (G5). |
| **Analyseurs au build** | Règles de qualité et de style vérifiées pendant la compilation, avec avertissements traités comme erreurs. | — |
| **Analyse statique de qualité** | Outil qui mesure la qualité du code (duplication, complexité, mauvaises pratiques) sans l'exécuter. | — |
| **Scanner de vulnérabilités (CVE)** | Outil qui détecte les failles connues dans les dépendances et les images. | Bloquant sur les failles critiques corrigeables. |
| **CVE** | Identifiant public d'une faille de sécurité connue. | — |
| **SBOM** | Inventaire des composants logiciels d'un livrable (nomenclature). | Utile pour réagir à une nouvelle CVE. |
| **Registre d'artefacts** | Entrepôt des livrables construits : images de conteneurs, paquets, bibliothèques. | — |
| **Coffre à secrets** | Service qui stocke et distribue les secrets (mots de passe, clés, jetons). | Jamais de secret dans le dépôt ni dans une conversation. |
| **Fournisseur d'identité** | Service d'authentification qui délivre des jetons et des *claims*. | — |
| **Orchestrateur de conteneurs** | Plateforme qui fait tourner et répartit les conteneurs de l'application. | Jamais touché par un agent (G3). |
| **Manifeste de déploiement** | Fichier qui décrit comment déployer une application sur l'orchestrateur. | Validé par **rendu local** par `ops-change`. |
| **Rendu** (des manifestes) | Génération locale du résultat final des manifestes, sans rien appliquer. | Preuve exigée par `review-platform`. |
| **Outil de déploiement GitOps** | Outil qui applique automatiquement sur un environnement l'état décrit dans un dépôt. | Seul acteur autorisé à modifier les environnements (G3). |
| **GitOps** | Méthode : l'état voulu des environnements est décrit dans git ; tout changement passe par une PR. | — |
| **Connecteur MCP** | Voir [§3](#3-les-briques-du-dispositif). Serveur local ou distant qui expose un service sous forme d'outils. | [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md). |
| **Jeton d'accès** | Secret qui autorise un connecteur à agir au nom d'une personne. | Stocké dans une variable d'environnement ou le coffre, jamais dans un fichier versionné. |
| **Variable d'environnement** | Valeur fournie au programme par le système, hors des fichiers versionnés. | Emplacement recommandé des jetons de connecteurs sur un poste. |
| **Observabilité** | Capacité à comprendre le fonctionnement d'un système à partir de ses **logs**, **traces** et **métriques**. | Skills `observability-code`, `observability-ops`. |
| **Sonde de santé** (*health check*) | Point d'entrée qui indique si l'application est prête ou vivante. | — |

---

## 7. Les concepts d'architecture logicielle

Utiles pour comprendre les rapports de revue et les specs. Les exemples sont volontairement indépendants du langage (C#, Java, TypeScript, Python…).

| Terme | Explication simple | Exemple / remarque |
|---|---|---|
| **Back / front** | Back : la partie serveur (règles métier, données, API). Front : l'interface utilisateur. | — |
| **Couche** | Partie du code qui a une responsabilité et des dépendances autorisées. | Domaine, application, infrastructure, exposition. |
| **Clean Architecture** | Organisation en couches dont les dépendances pointent vers le centre (le domaine métier). | Le domaine de la *facturation* ne dépend d'aucune base de données. |
| **Vertical Slice** | Organisation du code par fonctionnalité : une tranche regroupe point d'entrée, traitement, validation, accès aux données. | Dossier `facturation/export-impayes/`. |
| **CQRS** | Séparation des **commandes** (qui modifient) et des **requêtes** (qui lisent). | `ExporterImpayes` est une requête. |
| **DDD** (*Domain-Driven Design*) | Conception centrée sur le métier, avec son vocabulaire (langage omniprésent). | — |
| **Entité** | Objet métier qui a une identité stable. | Une facture. |
| **Objet valeur** | Objet défini par ses valeurs, sans identité, immuable. | Un montant avec sa devise. |
| **Agrégat** | Groupe d'objets modifié comme un tout, via une racine qui protège ses règles. | Facture + lignes de facture. |
| **Invariant** | Règle métier toujours vraie. | « Le total d'une facture est la somme de ses lignes. » |
| **Domaine anémique** | Entités sans comportement, dont les règles sont dispersées ailleurs. | Signalé par `review-architecture`. |
| **Événement de domaine** | Fait métier passé, publié pour informer d'autres parties. | `FacturePayée`. |
| **Contexte délimité** (*bounded context*) | Partie du système où un vocabulaire a un sens précis. | « Client » n'a pas le même sens en *facturation* et en *catalogue*. |
| **ORM** | Bibliothèque qui fait correspondre objets du code et tables de la base de données. | Source fréquente de N+1. |
| **Migration de base de données** | Script versionné qui fait évoluer le schéma de la base. | Doit être réversible ou accompagnée d'une note de migration. |
| **N+1** | Défaut de performance : une requête par élément d'une liste au lieu d'une seule. | Charger les clients un par un pour 500 factures. |
| **Transaction** | Ensemble d'opérations exécutées entièrement ou pas du tout. | — |
| **Concurrence** | Accès simultanés à la même donnée ; source de conflits si non gérée. | Deux paiements de la même facture en même temps. |
| **Messagerie asynchrone** | Système d'échange de messages entre services, sans attente de réponse immédiate. | — |
| **Outbox** | Technique qui enregistre les messages à envoyer dans la base, dans la même transaction que la donnée, avant de les publier sur la messagerie. | Évite d'envoyer un message pour une transaction annulée. |
| **Idempotence** | Propriété d'une opération qui peut être rejouée sans effet supplémentaire. | Un message de paiement reçu deux fois ne paie pas deux fois. |
| **API** | Interface par laquelle un programme en appelle un autre. | — |
| **Contrat d'API** | Description formelle des entrées, sorties et erreurs d'une API. | — |
| **OpenAPI** | Format standard de description d'API HTTP ; on peut en générer des clients. | La CI vérifie que les clients générés n'ont pas dérivé. |
| **RFC 7807 / Problem Details** | Format standard des réponses d'erreur HTTP. | — |
| **Pagination** | Découpage d'une longue liste en pages. | — |
| **Couture** (intégration) | Point de contact entre deux parties : contrat d'API, message, identité, migration. | Dimension de `review-integration`. |
| **Claims** | Informations sur l'utilisateur contenues dans son jeton (identité, rôles). | — |
| **RBAC** | Contrôle d'accès par rôles. | Seul le rôle « comptable » peut exporter. |
| **Multi-tenant** | Une même application sert plusieurs clients isolés les uns des autres. | Une fuite entre tenants est 🔴 bloquante. |
| **OWASP** | Organisation de référence et liste des risques de sécurité web les plus courants. | Base du canon `security-checklist`. |
| **Injection** (sécurité) | Faille où une donnée fournie par l'utilisateur est interprétée comme du code ou une requête. | — |
| **Monorepo** | Un seul dépôt pour plusieurs paquets ou applications. | — |
| **Socle commun** | Bibliothèque partagée par plusieurs modules. | Un changement y est **transverse**. |
| **Composant (front)** | Brique réutilisable d'interface. | Tableau des factures. |
| **État dérivé** | Valeur calculée à partir d'une autre ; à ne pas stocker en double. | Source fréquente d'incohérences front. |
| **Accessibilité** (a11y) | Capacité d'une interface à être utilisée par tous, y compris avec un handicap. Référentiel WCAG. | Navigation au clavier, contrastes. |
| **Core Web Vitals** | Indicateurs de performance perçue d'une page web (chargement, réactivité, stabilité visuelle). | — |
| **Logs structurés** | Journaux écrits sous forme de champs nommés plutôt que de texte libre. | Jamais de secret dans un log. |
| **Trace / identifiant de corrélation** | Suivi d'une requête à travers plusieurs services. | — |
| **Feature flag** | Interrupteur qui active une fonctionnalité sans redéployer. | — |
| **ADR** (*Architecture Decision Record*) | Fiche qui consigne une décision d'architecture : contexte, options, décision, conséquences. | `docs/adr/0007-lecture-vue-clients.md`. |
| **C4** | Modèle de diagrammes d'architecture en niveaux : Contexte, Conteneurs, Composants, Code. | Skill `diagram-c4`. |
| **Diagramme de séquence** | Diagramme qui montre les échanges dans le temps entre participants. | — |

---

## 8. Index alphabétique

Accessibilité · ADR · Agent · Agent caché · Agent visible · Agentique · Agrégat · Analyse statique de qualité · Analyseurs au build · Ancrage · API · Appel d'outil · À vérifier · Back / front · Biais d'ancrage · Biais de confirmation · Branche · Branche principale · Briefing · Brouillon « proposé par IA » · C4 · Calibrage · Campagne · Canon · CI · Claims · Clean Architecture · Coffre à secrets · Commit · Compaction · Composant · Concurrence · Connecteur (MCP) · Contexte · Contexte délimité · Contrat d'API · Contrat de mise en œuvre · Contre-vérification · Contrôle de forme · Conventional Commits · Convergence · Coordinateur · `Corrige:` · Core Web Vitals · Couche · Couture · CQRS · Critère d'acceptation · CVE · Date de coupure · DDD · Definition of Done · Demande de délégation · Dépôt de doctrine · Description / déclencheurs · Dette relevée · Diagramme de séquence · Dimension · Dispositif · Doctrine · Doctrine commune · Doctrine du dépôt · Domaine anémique · Doublure de test · Éditeur · En-tête « généré » · Entité · Épinglage · État dérivé · Événement de domaine · Faux positif · Feature flag · Fichier d'instructions du dépôt · Fil de revue · Finding · Formateur · Forge · Fournisseur de modèle · Fournisseur d'identité · Frontière à la méthode · Gabarit de PR · Gate · Gate CI · Gherkin · git · GitOps · Hallucination · Harnais d'agents · HEAD poussé · Hook pre-commit · IA générative · Idempotence · Identifiant de finding · Injection (sécurité) · Injection de prompt · INVEST · Invariant · Jeton d'accès · Journal des choix · Lint · Lint des commits · Liste blanche · LLM · Logs structurés · Lot · Mandat d'autonomie · Manifeste de déploiement · Matrice de couverture · Merge / squash · Messagerie asynchrone · Métadonnées · Migration de base de données · Mode dégradé · Modèle · Modèle hébergé en interne · Monorepo · Multi-tenant · N+1 · Non-reproductibilité · Note de migration · Objet valeur · Observabilité · Occurrences sœurs · OpenAPI · Orchestrateur de conteneurs · Origine · ORM · Outbox · Outil · Outil de déploiement GitOps · Outil de ticketing · OWASP · Pagination · Passage de relais · Permission · Pied de commit · Pipeline · Plafond · Plan · Plancher · Post résumé · Posture · PR · Preuve · Projection · Prompt · Prompt système · Protection de branche · RBAC · Re-revue · Refactor opportuniste · Registre d'artefacts · Règle du doute · Rendu · Rétrocompatibilité · Rétro-spec · RFC 7807 · Rouge / vert / refactor · Runbook · SBOM · Scanner de vulnérabilités · Self-review · SemVer · Session · Session principale · Sévérité · SHA · Skill · Skill de méthode · Skill de stack · Socle commun · Sonde de santé · Sous-agent · Spec technique · Spec technico-fonctionnelle · Stack de correction · TDD · Température · Test de caractérisation · Test de reproduction · Test unitaire / d'intégration / de bout en bout · Ticket · Token · Trace · Tranche · Transaction · Triage · User story · Variable d'environnement · Version de doctrine · Vertical Slice · Violation / érosion · Wiki · Worker · Worktree · Zone grise.

---

## 9. Adapter à votre contexte

- **Faites votre table de correspondance.** Ajoutez en tête de votre version de ce lexique un tableau « fonction générique → outil chez nous » (forge, outil de ticketing, wiki, CI, harnais d'agents, registre d'artefacts, scanner, coffre à secrets, fournisseur d'identité, orchestrateur, outil GitOps). Gardez le reste du guide en termes génériques : il restera valable si vous changez d'outil.
- **Fixez les mots qui prêtent à confusion.** PR ou MR ? Finding ou constat ? Lot ou batch ? Choisissez **un** terme et tenez-vous-y dans la doctrine, les gabarits et les étiquettes.
- **Alignez les étiquettes.** Les étiquettes de l'outil de ticketing (`ia-proposé`, `ia-finding`, `ia-finding/confirmé`, `ia-finding/faux-positif`) doivent correspondre exactement aux termes de ce lexique, sinon la mesure (G6) devient impossible.
- **Ajoutez votre vocabulaire métier.** Le lexique de votre domaine (ce que signifie « client », « contrat », « dossier » chez vous) aide autant les agents que les nouveaux arrivants. Placez-le dans la doctrine du dépôt et déclarez-le dans le fichier d'instructions (G2).
- **Décision à prendre — langue des termes.** Option A : termes français partout (plus accessible). Option B : termes anglais d'usage (*finding*, *slice*, *worker*) conservés tels quels (alignés sur la littérature). **Recommandation** : français pour les concepts, anglais conservé quand il est d'usage courant dans l'équipe, avec l'équivalent dans ce lexique.

---

## 10. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) : les principes P1-P15 et G1-G6 cités dans ce lexique.
- [03 — Architecture de référence](03-architecture-de-reference.md) : les briques du dispositif en situation.
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) : le vocabulaire de la revue en pratique.
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md).
- [23 — Choisir son outillage](23-choisir-son-outillage.md) : faire la correspondance entre fonctions génériques et outils.

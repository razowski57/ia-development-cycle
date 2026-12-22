# 20 — Feuille de route d'adoption : de zéro à un dispositif industrialisé

> **À qui s'adresse ce document** : à la direction (sponsor), au responsable de la mise en place, aux architectes, aux managers d'équipe et aux futurs référents IA.
> **Ce que vous saurez après l'avoir lu** : les prérequis à réunir avant de commencer, comment situer votre organisation sur une échelle de maturité, les cinq phases d'un déploiement (avec livrables, durées et critères de décision), comment choisir l'équipe et les tickets pilotes, comment accompagner le changement, ce que cela coûte, quels risques surveiller, et un plan type sur six mois.
> **Temps de lecture** : 40 minutes.

## Sommaire

1. [Résumé](#résumé)
2. [Les prérequis avant de commencer](#1-les-prérequis-avant-de-commencer)
3. [Le modèle de maturité, niveaux 0 à 5](#2-le-modèle-de-maturité-niveaux-0-à-5)
4. [Les cinq phases du déploiement](#3-les-cinq-phases-du-déploiement)
5. [Choisir l'équipe et les tickets pilotes](#4-choisir-léquipe-et-les-tickets-pilotes)
6. [Conduire le changement](#5-conduire-le-changement)
7. [Budget et coûts](#6-budget-et-coûts)
8. [Les risques du déploiement](#7-les-risques-du-déploiement)
9. [Plan type sur six mois](#8-plan-type-sur-six-mois)
10. [Adapter à votre contexte](#9-adapter-à-votre-contexte)
11. [Pour aller plus loin](#10-pour-aller-plus-loin)

---

## Résumé

Introduire l'IA dans le développement n'est pas un achat de licences : c'est un **changement de méthode de travail**. Il réussit quand il est **progressif**, **mesuré** et **gouverné**.

- **Ne commencez pas sans socle** : une CI fiable, des tests automatisés, des conventions écrites, un sponsor et un cadre juridique validé. L'IA amplifie ce qui existe : elle amplifie aussi le désordre.
- **Situez-vous** sur une échelle de maturité de 0 (usage individuel non encadré) à 5 (amélioration continue pilotée par les métriques). On monte **un niveau à la fois** : chaque niveau a des critères de passage vérifiables.
- **Déployez en cinq phases** : diagnostic → cadrage → pilote (une équipe, un dépôt, 6 à 8 semaines) → extension → industrialisation. Chaque passage de phase est une **décision go / no-go** fondée sur des critères écrits à l'avance.
- **Accompagnez les personnes** : les craintes (remplacement, surveillance, perte de compétence) sont légitimes et doivent recevoir des réponses concrètes, notamment la règle « tendances d'équipe, jamais d'évaluation individuelle ».
- **Budgétez tout** : licences et consommation, mais aussi le temps de formation, le temps de relecture humaine et le temps de maintenance de la doctrine (souvent oublié).
- Un plan réaliste pour passer de 0 à 3 sur une première équipe, et préparer l'extension, prend **environ six mois**.

> **La phrase à retenir :** *on n'industrialise que ce qu'on a mesuré sur un pilote ; on ne mesure que ce qu'on a défini avant de commencer.*

---

## 1. Les prérequis avant de commencer

### 1.1 Les prérequis et pourquoi ils comptent

| Prérequis | Pourquoi c'est indispensable | Comment vérifier | Si absent |
|---|---|---|---|
| **CI fiable** | La CI est la source de vérité (P14). Une CI rouge en permanence ou instable empêche de savoir si un changement proposé par un agent casse quelque chose. | Taux de pipelines verts sur la branche principale > 90 % sur un mois ; tests instables (« flaky ») identifiés et isolés. | Stabiliser la CI **avant** le pilote. C'est souvent le premier chantier. |
| **Tests automatisés** | Le TDD (P7) et la preuve par l'outil (P11) supposent qu'on sait écrire et lancer des tests en quelques minutes. | Une commande unique lance les tests en local ; un développeur sait ajouter un test sur le module pilote. | Choisir un dépôt pilote mieux couvert, ou commencer par un chantier « tests » assisté par IA (niveau 1). |
| **Conventions écrites** | Les agents ne devinent pas les règles non écrites (P12). Sans conventions, ils signalent des « défauts » qui sont des choix assumés : c'est la première source de faux positifs. | Il existe des conventions de code, des ADR, des specs, et on sait **où** elles sont. | Rédiger un premier fichier d'instructions du dépôt (G2) et une poignée d'ADR pendant le cadrage. |
| **Conventions outillées** | Une règle non outillée dérive (G5). | Lint, formatage, gabarit de PR et gates CI existent. | Les ajouter progressivement ; prioriser le lint des messages de commit et le gabarit de PR. |
| **Forge avec revue de PR** | Le dispositif repose sur des PR relues, des fils de revue résolvables et une branche principale protégée. | Toute modification passe par une PR ; au moins une approbation humaine requise. | Instaurer la revue de PR avant toute IA. |
| **Sponsor** | Un déploiement touche le budget, l'organisation du temps et la culture. Sans sponsor, il s'arrête au premier arbitrage difficile. | Une personne de la direction a validé les objectifs, le budget et le calendrier, et accepte d'en parler publiquement. | Ne pas lancer de pilote : rester au niveau 1 (charte + assistance). |
| **Cadre juridique et sécurité** | Le code source, les tickets et parfois des données personnelles partent vers un modèle. Il faut savoir où, pour combien de temps, et à quelles conditions. | Politique de données validée (classification, ce qui peut sortir), contrats fournisseurs relus (rétention, non-entraînement, localisation), analyse RGPD, position sur le règlement européen sur l'IA (AI Act), charte d'usage publiée. | Bloquant pour tout usage sur du code réel. Voir [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md). |
| **Temps alloué** | Apprendre une méthode prend du temps. Un pilote mené « en plus » du travail normal échoue. | Le planning de l'équipe pilote prévoit 10 à 20 % de capacité pour l'apprentissage et les retours. | Négocier la capacité avec le sponsor avant de démarrer. |
| **Outil de ticketing structuré** | Les agents de triage et d'implémentation partent du ticket ; un ticket vide produit un travail vide. | Les tickets ont une description, des critères d'acceptation et un type (bug, story). | Introduire un gabarit de ticket ; s'appuyer sur `story-writer` au niveau 2. |

### 1.2 Checklist des prérequis

- [ ] La CI de la branche principale est verte plus de 90 % du temps.
- [ ] Les tests se lancent en local par une seule commande documentée.
- [ ] Les conventions de code, ADR et specs existent et leur emplacement est connu.
- [ ] Le format des messages de commit est vérifié automatiquement (ou le sera pendant le cadrage).
- [ ] Toute modification passe par une PR relue ; la branche principale est protégée.
- [ ] Un sponsor a validé objectifs, budget et calendrier.
- [ ] La politique de données et les contrats fournisseurs ont été validés par le juridique et la sécurité.
- [ ] Une charte d'usage de l'IA est rédigée (voir [modèle de charte d'usage](modeles/modele-charte-usage-ia.md)).
- [ ] La capacité de l'équipe pilote est réservée (10 à 20 %).
- [ ] Les secrets sont dans un coffre à secrets, jamais dans le code ni dans les tickets.

### 1.3 Décision à prendre : démarrer avec des prérequis incomplets ?

| Option | Pour | Contre |
|---|---|---|
| **A — Attendre que tout soit réuni** | Pilote propre, mesures interprétables. | Peut repousser le démarrage de plusieurs mois ; l'usage non encadré continue pendant ce temps. |
| **B — Démarrer au niveau 1 en parallèle des chantiers de socle** | Encadre tout de suite l'usage existant ; l'IA aide à construire le socle (tests, documentation). | Demande de la discipline pour ne pas « sauter » au niveau 3 trop tôt. |
| **C — Démarrer le pilote complet malgré tout** | Rapide. | Résultats faussés (faux positifs, CI rouge), mauvaise première impression, risque juridique. |

**Recommandation** : **B**. Le cadre juridique reste, lui, **non négociable** : aucun code réel ne part vers un modèle avant sa validation.

---

## 2. Le modèle de maturité, niveaux 0 à 5

### 2.1 Vue d'ensemble

```mermaid
flowchart LR
    N0["Niveau 0<br/>Usage individuel<br/>non encadré"]:::decision
    N1["Niveau 1<br/>Assistance encadrée<br/>par une charte"]:::actor
    N2["Niveau 2<br/>Agents de lecture, triage<br/>et self-review"]:::core
    N3["Niveau 3<br/>Implémentation par tranches<br/>et revue multi-dimensions"]:::core
    N4["Niveau 4<br/>Doctrine gouvernée, mesurée,<br/>campagnes d'audit"]:::tech
    N5["Niveau 5<br/>Amélioration continue<br/>pilotée par les métriques"]:::store

    N0 -->|"charte, outils validés"| N1
    N1 -->|"fichier d'instructions,<br/>plancher de self-review"| N2
    N2 -->|"TDD outillé,<br/>revue avec matrice"| N3
    N3 -->|"dépôt de doctrine,<br/>métriques collectées"| N4
    N4 -->|"boucle G6 active,<br/>evals systématiques"| N5

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : rouge = situation à risque · jaune = usage encadré mais individuel · bleu = agents intégrés au cycle de développement · violet = dispositif gouverné · vert = dispositif qui s'améliore de lui-même. Les flèches portent les conditions principales de passage.

### 2.2 Tableau des niveaux

| Niveau | Ce qu'on observe | Agents et skills typiques | Principaux risques | Principes en jeu |
|---|---|---|---|---|
| **0 — Usage individuel non encadré** | Chacun utilise l'outil de son choix, souvent avec un compte personnel. Du code et des tickets partent vers des services non validés. Aucun partage de pratique. | Aucun agent défini ; conversation libre. | Fuite de données, propriété intellectuelle incertaine, qualité variable, « IA de l'ombre ». | Aucun. |
| **1 — Assistance encadrée par une charte** | Une charte d'usage publiée ; des outils validés et des comptes d'entreprise ; une formation de sensibilisation. L'IA sert d'assistant conversationnel et de complétion. | Pas encore d'agent spécialisé. Éventuellement `doc-converter`, `user-doc` en usage libre. | Usages hétérogènes ; code plausible accepté sans test ; dépendance à l'expertise individuelle de « prompt ». | P1, P5, P13 |
| **2 — Agents de lecture, de triage et self-review** | Un fichier d'instructions dans chaque dépôt pilote. Des agents **en lecture seule** préparent les tickets ; une self-review outillée passe avant chaque PR. Premières étiquettes de findings. | `ticket-triage`, `story-writer`, `brainstorm`, `self-review` (+ `review-back`, `review-front`, `review-tests`), skills `common-doctrine`, `review-protocol`, canons de correctness. | Faux positifs nombreux si la doctrine du dépôt n'est pas déclarée (G2) ; confiance excessive dans les rapports. | P2, P3, P4, P5, P6, P10, P12 |
| **3 — Implémentation par tranches et revue multi-dimensions** | Les stories sont découpées en tranches TDD exécutées par des agents neufs. Les PR importantes passent une revue formelle multi-dimensions avec matrice de couverture ; les corrections sont tracées (`Corrige: <id>`). | `feature-implement`, `bug-fix`, `implementer`, `review-coordinator` et tous les `review-*`, `review-fix`, skills `tdd`, `subagent-driven-development`, `review-publication`, `review-thread-fix`, `git-conventions`. | Surcharge de relecture humaine ; dérive des copies locales de la doctrine ; coût. | P7, P8, P9, P11, P14 |
| **4 — Doctrine gouvernée, mesurée, campagnes d'audit** | Un dépôt de doctrine versionné (SemVer), revu par PR, distribué ; chaque projet épingle une version. Les métriques sont collectées. Des campagnes d'audit et de chasse aux bugs sont lancées. Les agents de plateforme sont en service. | `repo-audit`, `portfolio-audit`, `bug-hunter`, `ci-change`, `ops-change`, skill `team-metrics`, `audit-method`. | Bureaucratie de la doctrine ; métriques détournées en surveillance individuelle. | G1, G3, G4, G5, P15 |
| **5 — Amélioration continue pilotée par les métriques** | Les findings récurrents deviennent des items de plancher ; les faux positifs récurrents corrigent la doctrine ; chaque version de doctrine passe des évaluations (« evals ») avant publication ; le ROI est suivi honnêtement. | Tout le catalogue ; jeux d'évaluation ; rituels de rétrospective du dispositif. | Optimiser l'indicateur au lieu du résultat ; complaisance. | G6, P10, P11 |

### 2.3 Critères de passage

Un niveau est **atteint** quand **tous** ses critères sont vrais pendant au moins un mois. Les seuils sont **indicatifs** : fixez les vôtres pendant le cadrage et écrivez-les.

**De 0 à 1**

- [ ] Une charte d'usage est publiée, connue et signée (ou acceptée) par les personnes concernées.
- [ ] Les outils autorisés sont listés ; les comptes personnels pour du code de l'entreprise sont interdits.
- [ ] La politique de données précise ce qui peut être envoyé à un modèle et ce qui ne le peut pas.
- [ ] Au moins 80 % des développeurs ont suivi la sensibilisation.

**De 1 à 2**

- [ ] Chaque dépôt concerné a un fichier d'instructions du dépôt (G2) qui indique où trouver ADR, specs et conventions.
- [ ] Les agents de lecture (`ticket-triage`) n'ont **aucun droit d'action** (P4), vérifié dans leur configuration.
- [ ] Une self-review avec plancher écrit (P10) est faite sur au moins 50 % des PR de l'équipe.
- [ ] Les findings sont étiquetés « confirmé » ou « faux positif » ; le taux de faux positifs est connu.

**De 2 à 3**

- [ ] Le TDD est la règle : chaque tranche montre un test vu rouge puis vert (P7).
- [ ] Les agents d'implémentation ne commitent pas, ne poussent pas, n'ouvrent pas de PR (P1).
- [ ] Les revues formelles produisent une matrice de couverture complète (aucune ligne du plancher sans statut).
- [ ] Les corrections sont tracées par les footers `Corrige: <id>` et `Refs: PROJ-123`.
- [ ] Le taux de faux positifs est stable ou en baisse sur deux mois consécutifs.

**De 3 à 4**

- [ ] La doctrine vit dans un dépôt de doctrine versionné, revu par PR ; chaque projet épingle une version (G1) ; aucune copie locale éditée.
- [ ] Un propriétaire de la doctrine et des mainteneurs sont nommés, avec du temps alloué.
- [ ] Le tableau de bord d'équipe est publié chaque mois (tendances d'équipe uniquement).
- [ ] Au moins une campagne d'audit a été menée et son plan d'action suivi.
- [ ] Les agents de plateforme ne touchent jamais un environnement (G3) ; les confirmations de commandes restent actives par défaut (G4).

**De 4 à 5**

- [ ] Chaque publication de doctrine passe un jeu d'évaluations, dont la non-régression du plancher.
- [ ] Au moins deux items de plancher ont été ajoutés à partir de findings récurrents (G6), et au moins une correction de skill à partir de faux positifs récurrents.
- [ ] Les défauts échappés en production sont analysés pour savoir quel item de plancher aurait dû les trouver.
- [ ] Une estimation de ROI documentée, avec ses hypothèses et ses limites, est revue au moins deux fois par an.

### 2.4 Auto-évaluation rapide

Répondez par oui ou non. Votre niveau est le **dernier niveau dont toutes les réponses sont oui**.

| # | Question | Niveau |
|---|---|---|
| 1 | Savez-vous quels outils d'IA sont utilisés aujourd'hui, par qui, avec quelles données ? | 1 |
| 2 | Existe-t-il une charte d'usage publiée et des outils validés ? | 1 |
| 3 | Chaque dépôt dit-il, dans un fichier lu par les agents, où sont ses décisions et ses specs ? | 2 |
| 4 | Les agents qui lisent des tickets sont-ils techniquement privés de tout droit d'action ? | 2 |
| 5 | Connaissez-vous votre taux de faux positifs en revue assistée ? | 2 |
| 6 | Le code produit par un agent commence-t-il toujours par un test vu rouge ? | 3 |
| 7 | Une revue formelle dit-elle ce qui **n'a pas** été vérifié ? | 3 |
| 8 | La doctrine est-elle versionnée, revue par PR et épinglée par projet ? | 4 |
| 9 | Publiez-vous des tendances d'équipe sans jamais d'indicateur individuel ? | 4 |
| 10 | Une nouvelle version de doctrine est-elle évaluée avant publication ? | 5 |
| 11 | Un finding récurrent devient-il, par un processus écrit, un item de plancher ? | 5 |

### 2.5 Pièges fréquents sur l'échelle

| Piège | Symptôme | Parade |
|---|---|---|
| **Sauter le niveau 2** | On lance de l'implémentation par agents sans plancher de revue : le code arrive vite, les défauts aussi. | Toujours installer la self-review **avant** l'implémentation déléguée. |
| **Rester au niveau 1 en se croyant au niveau 3** | « Tout le monde utilise l'IA » mais aucun plancher, aucune mesure. | Utiliser l'auto-évaluation ; demander des preuves (matrices, étiquettes). |
| **Monter au niveau 4 par la bureaucratie** | Comité, processus et registre existent, mais aucune métrique ne remonte. | La gouvernance se justifie par les données ; sans mesure, restez au niveau 3. |
| **Évaluer les personnes** | Le tableau de bord classe les développeurs. | Règle éthique non négociable : voir [22 — Mesure](22-mesure-et-amelioration-continue.md). |

---

## 3. Les cinq phases du déploiement

### 3.1 Vue d'ensemble

```mermaid
flowchart LR
    P1["1. Diagnostic<br/>2 à 3 semaines"]:::core
    G1{"Go cadrage ?"}:::decision
    P2["2. Cadrage<br/>3 à 4 semaines"]:::core
    G2{"Go pilote ?"}:::decision
    P3["3. Pilote<br/>1 équipe, 1 dépôt<br/>6 à 8 semaines"]:::tech
    G3{"Go extension ?"}:::decision
    P4["4. Extension<br/>par vagues<br/>2 à 4 mois"]:::tech
    G4{"Go industrialisation ?"}:::decision
    P5["5. Industrialisation<br/>en continu"]:::store

    P1 --> G1 -->|"oui"| P2 --> G2 -->|"oui"| P3 --> G3 -->|"oui"| P4 --> G4 -->|"oui"| P5
    G2 -.->|"non : compléter le socle"| P2
    G3 -.->|"non : prolonger ou réorienter"| P3
    G4 -.->|"non : consolider"| P4

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = phases de préparation · violet = phases d'usage réel · vert = régime permanent · losange rouge = décision go / no-go prise par le sponsor sur des critères écrits.

| Phase | Durée indicative | Objectif | Livrables | Niveau visé en sortie |
|---|---|---|---|---|
| 1. Diagnostic | 2 à 3 semaines | Savoir d'où l'on part | Rapport de diagnostic, niveau de maturité actuel, carte des risques | 0 ou 1 (constaté) |
| 2. Cadrage | 3 à 4 semaines | Fixer les règles, les outils, les mesures | Charte, choix d'outillage, doctrine v0.1, fichier d'instructions du dépôt pilote, mesures de référence, critères go / no-go | 1 |
| 3. Pilote | 6 à 8 semaines | Prouver la valeur sur un périmètre réduit | Doctrine v1.0, métriques du pilote, rétrospective, recommandation | 2 puis 3 sur l'équipe pilote |
| 4. Extension | 2 à 4 mois | Étendre par vagues sans perdre la qualité | Équipes formées, référents nommés, skills de stack instanciés, tableau de bord multi-équipes | 3 sur les équipes étendues |
| 5. Industrialisation | Permanent | Gouverner, mesurer, améliorer | Gouvernance en place, campagnes d'audit, boucle d'amélioration, revue de ROI | 4 puis 5 |

### 3.2 Phase 1 — Diagnostic

**Objectif** : obtenir une photographie honnête de la situation, sans jugement.

Activités :

1. **Inventorier les usages existants** : quels outils, quels comptes, quelles données. Un sondage anonyme donne des réponses plus sincères qu'un recensement nominatif.
2. **Évaluer le socle** : stabilité de la CI, couverture et rapidité des tests, existence et emplacement des conventions, ADR et specs, qualité des tickets.
3. **Rencontrer les rôles** : développeurs, architectes, PO / BA, QA, sécurité, juridique, exploitation. Recueillir attentes et craintes.
4. **Identifier les contraintes** : réglementation sectorielle, clauses clients, localisation des données, réseau (accès sortant restreint ?).
5. **Positionner l'organisation** sur l'échelle de maturité (§2.4).

Livrables :

- Rapport de diagnostic (5 à 10 pages) : usages, socle, contraintes, niveau constaté.
- Carte des risques (voir §7) priorisée.
- Liste des candidats au pilote (équipes et dépôts).

**Go / no-go vers le cadrage** :

- [ ] Le sponsor a lu le diagnostic et maintient l'objectif.
- [ ] Aucun obstacle juridique rédhibitoire n'a été identifié (ou un plan pour le lever existe).
- [ ] Au moins une équipe candidate au pilote remplit les prérequis techniques.

### 3.3 Phase 2 — Cadrage

**Objectif** : fixer les règles du jeu **avant** de jouer.

Activités :

1. **Rédiger et publier la charte d'usage** ([modèle](modeles/modele-charte-usage-ia.md)).
2. **Choisir l'outillage** : harnais d'agents, modèles, connecteurs (MCP). Voir [23 — Choisir son outillage](23-choisir-son-outillage.md).
3. **Créer le dépôt de doctrine** en version `0.1.0` : principes P1-P15, quelques agents (lecture, triage, self-review), les canons de revue utiles au dépôt pilote. Voir [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md).
4. **Rédiger le fichier d'instructions du dépôt pilote** (G2) : règles clés, commandes de build et de test, emplacement des ADR, specs et conventions ([modèle](modeles/modele-fichier-instructions-depot.md)).
5. **Outiller les conventions** (G5) : lint des messages de commit, gabarit de PR, étiquettes de findings dans l'outil de ticketing.
6. **Mesurer la situation de référence** (« baseline ») sur les 2 à 3 derniers mois : délai de cycle, passes de revue par PR, défauts échappés. Sans référence, aucune comparaison n'est possible. Voir [22 — Mesure](22-mesure-et-amelioration-continue.md).
7. **Écrire les critères go / no-go du pilote**, chiffrés, validés par le sponsor.
8. **Former l'équipe pilote** (1 à 2 jours, voir §5.3).

Livrables :

- Charte d'usage publiée.
- Décision d'outillage documentée (ADR).
- Dépôt de doctrine v0.1.0 ; fichier d'instructions du dépôt pilote.
- Tableau des mesures de référence.
- Critères go / no-go du pilote signés par le sponsor.

**Go / no-go vers le pilote** :

- [ ] La charte et la politique de données sont validées par le juridique et la sécurité.
- [ ] Les outils sont installés et fonctionnent sur les postes de l'équipe pilote, avec confirmations de commandes actives (G4).
- [ ] La baseline est mesurée.
- [ ] L'équipe pilote est formée et sa capacité est réservée.

### 3.4 Phase 3 — Pilote (une équipe, un dépôt, 6 à 8 semaines)

**Objectif** : prouver, chiffres à l'appui, que le dispositif améliore la qualité et ne dégrade ni la sécurité ni le délai, et faire mûrir la doctrine au contact du réel.

Déroulé recommandé :

| Semaines | Contenu | Niveau pratiqué |
|---|---|---|
| 1 à 2 | Triage des tickets (`ticket-triage`), user stories (`story-writer`), self-review avant chaque PR. Correction rapide du fichier d'instructions à chaque faux positif dû à une doctrine non trouvée. | 2 |
| 3 à 4 | Premières stories en tranches TDD (`feature-implement`, `implementer`), premiers correctifs (`bug-fix`). Revue formelle (`review-coordinator`) sur 2 ou 3 PR choisies. | 2 → 3 |
| 5 à 6 | Généralisation à la plupart des tickets du sprint ; traitement des fils de revue avec `review-fix` ; traçabilité `Corrige:` systématique. | 3 |
| 7 à 8 | Stabilisation, mesures finales, rétrospective du pilote, publication de la doctrine `1.0.0`. | 3 |

Rituels du pilote :

- **Point hebdomadaire de 30 minutes** : faux positifs de la semaine, questions des agents, ajustements de doctrine.
- **Démonstration** à mi-parcours, ouverte aux autres équipes : un ticket réel, de bout en bout.
- **Journal du pilote** : décisions prises, incidents, surprises. Il alimente la rétrospective.

Livrables :

- Métriques du pilote comparées à la baseline.
- Rétrospective du pilote ([modèle](modeles/modele-retrospective-pilote.md)).
- Doctrine `1.0.0` avec changelog et registre des décisions de doctrine ([modèle](modeles/modele-registre-doctrine.md)).
- Recommandation au sponsor : étendre, prolonger, réorienter ou arrêter.

**Critères go / no-go vers l'extension** (seuils indicatifs à adapter) :

| Critère | Seuil indicatif | Pourquoi |
|---|---|---|
| Incidents de sécurité ou de confidentialité liés à l'IA | 0 | Non négociable. |
| Taux de faux positifs en revue assistée | < 30 % et en baisse | Au-delà, l'équipe cesse de lire les rapports. |
| Défauts échappés en production sur le périmètre pilote | Pas de hausse par rapport à la baseline | La vitesse ne doit pas se payer en qualité. |
| Délai de cycle médian | Stable ou en baisse | Un gain de qualité avec un délai très dégradé n'est pas soutenable. |
| Stabilité de la CI | Pas de dégradation | P14. |
| Satisfaction de l'équipe pilote | ≥ 3,5 / 5, et une majorité souhaitant continuer | Sans adhésion, l'extension échoue. |
| Doctrine | Version `1.0.0` publiée, épinglée par le dépôt pilote | Prérequis de l'extension (G1). |

> Un **no-go** n'est pas un échec : c'est le pilote qui fait son travail. Les options sont alors : prolonger de 4 semaines avec des corrections ciblées, changer de dépôt pilote, revoir l'outillage, ou suspendre en restant au niveau 1.

### 3.5 Phase 4 — Extension

**Objectif** : étendre par **vagues** de deux à trois équipes, sans diluer la qualité.

Activités :

1. **Nommer un référent par équipe** (voir §5.4), formé par l'équipe pilote.
2. **Instancier les skills de stack** pour chaque nouvelle stack (`back-clean-code`, `front-testing`, etc.) : la doctrine générique ne suffit pas, chaque stack a ses conventions.
3. **Rédiger le fichier d'instructions de chaque dépôt** avant d'y lancer un agent.
4. **Former** chaque vague (§5.3), en s'appuyant sur des exemples tirés du pilote.
5. **Étendre le tableau de bord** à toutes les équipes, toujours en tendances d'équipe.
6. **Ouvrir les revues formelles multi-dimensions** aux PR à risque (sécurité, migrations de données, contrats d'API).

Livrables : équipes formées et référents nommés ; skills de stack publiés ; tableau de bord multi-équipes ; bilan de chaque vague.

**Go / no-go vers l'industrialisation** :

- [ ] Toutes les équipes étendues atteignent les critères du niveau 3.
- [ ] Le taux de faux positifs agrégé reste sous le seuil fixé.
- [ ] Le propriétaire de la doctrine et les mainteneurs ont du temps alloué durablement.
- [ ] Le budget récurrent (licences, consommation, maintenance) est validé.

### 3.6 Phase 5 — Industrialisation

**Objectif** : faire du dispositif un fonctionnement normal, gouverné et qui s'améliore.

- Gouvernance complète : comité, revue périodique, RACI (voir [21](21-gouvernance-de-la-doctrine.md)).
- Campagnes : audits de dépôts (`repo-audit`), audit de portefeuille (`portfolio-audit`), chasse aux bugs (`bug-hunter`), planifiées et budgétées.
- Mesure et boucle d'amélioration (G6), évaluations avant chaque publication de doctrine (voir [22](22-mesure-et-amelioration-continue.md)).
- Intégration dans l'onboarding de chaque nouvel arrivant ([18 — Onboarding](18-onboarding.md)).
- Revue semestrielle du ROI et de l'outillage.

---

## 4. Choisir l'équipe et les tickets pilotes

### 4.1 L'équipe pilote

| Critère | Recommandation | Pourquoi |
|---|---|---|
| **Volontariat** | Équipe volontaire, ou au minimum un manager et un référent volontaires | Un pilote imposé mesure la résistance, pas le dispositif. |
| **Taille** | 3 à 8 personnes | Assez pour des retours variés, assez peu pour ajuster vite. |
| **Mélange d'expérience** | Seniors et juniors | Les juniors révèlent les besoins de formation ; les seniors détectent les propositions plausibles mais fausses. |
| **Rôles présents** | Développeurs, au moins un architecte ou tech lead, un PO / BA disponible | Le pilote doit couvrir le cycle complet, du ticket à la PR. |
| **Période** | Hors période de livraison critique | La courbe d'apprentissage ralentit les premières semaines. |
| **Représentativité** | Une stack et un type de travail courants dans l'entreprise | Les conclusions doivent être transposables. |
| **Référent** | Une personne motivée, crédible techniquement, avec 20 % de son temps | Elle deviendra formatrice pour les vagues suivantes. |

### 4.2 Le dépôt pilote

- [ ] CI verte et rapide (retour en moins de 30 minutes idéalement).
- [ ] Tests automatisés en place sur les modules concernés.
- [ ] Conventions, ADR et specs existants, ou rédigeables pendant le cadrage.
- [ ] Pas de données de production dans le dépôt ; secrets dans un coffre à secrets.
- [ ] Niveau de criticité moyen : ni un prototype jetable, ni le cœur réglementaire du produit.

### 4.3 Les tickets pilotes

| Bon ticket pilote | Ticket à éviter au début |
|---|---|
| Bug avec étapes de reproduction claires | Bug intermittent non reproductible |
| Petite story bien spécifiée (critères d'acceptation, exemples) | Story floue, « à préciser en route » |
| Refactoring couvert par des tests existants | Refactoring transverse touchant dix modules |
| Ajout de tests sur un module peu couvert | Migration de données irréversible |
| Documentation (spec rétroactive, guide utilisateur) | Changement de sécurité critique (authentification, droits) les deux premières semaines |
| Ajout d'un endpoint suivant un modèle existant | Choix d'architecture structurant non encore tranché |

Recommandations :

- Visez un **mélange** : environ 40 % de bugs, 40 % de petites stories, 20 % de refactoring, tests ou documentation.
- **Ne triez pas les tickets pour flatter le résultat** : notez la proportion de tickets « faciles » dans la rétrospective.
- Gardez une trace des tickets **non adaptés** à l'IA : c'est une information précieuse.

### 4.4 Exemple fil rouge

Chez **Exemplia**, l'équipe pilote est celle du module **catalogue** de l'application **Atlas** : cinq développeurs (dont deux juniors), une architecte, une PO. La CI est verte à 94 %, les tests couvrent bien le back, moins le front. Les premiers tickets retenus sont :

- `PROJ-123` — bug : le filtre par catégorie ignore les produits archivés ;
- `PROJ-131` — story : exporter le catalogue au format CSV ;
- `PROJ-137` — ajouter des tests sur le calcul des prix promotionnels.

Ont été écartés pour les deux premières semaines : la refonte des droits d'accès au catalogue et la migration du schéma de stockage des images.

### 4.5 Décision à prendre : comparer avec quoi ?

| Option | Pour | Contre |
|---|---|---|
| **A — Avant / après sur la même équipe** | Simple, même contexte. | Effet de saison, effet de nouveauté, tickets différents. |
| **B — Équipe témoin sans IA en parallèle** | Comparaison plus robuste. | Équipes rarement comparables ; l'équipe témoin peut se sentir exclue. |
| **C — Comparaison par type de ticket** (mêmes catégories avant et pendant) | Réduit le biais de sélection. | Demande un étiquetage rigoureux. |

**Recommandation** : **A + C**. Mesurez avant / après **par type de ticket**, et présentez les résultats avec leurs limites (voir [22](22-mesure-et-amelioration-continue.md#8-estimer-le-roi-honnêtement)).

---

## 5. Conduire le changement

### 5.1 Les craintes et les réponses

| Crainte | Ce qu'elle dit vraiment | Réponse concrète |
|---|---|---|
| « L'IA va me remplacer. » | Peur pour son emploi et sa valeur. | Les agents préparent, proposent et vérifient ; les humains décident et signent (P1). Le métier se déplace vers la spécification, la décision et la relecture. Le sponsor doit le dire explicitement et publiquement. |
| « Je vais perdre mes compétences. » | Peur de devenir dépendant. | Le TDD et la validation de chaque plan gardent l'humain dans la boucle de raisonnement. Prévoir des tickets traités sans IA pour les juniors, et des revues pédagogiques. |
| « On va me surveiller. » | Peur que les métriques servent à évaluer les personnes. | Règle écrite : **tendances d'équipe, jamais d'évaluation individuelle**. Agrégation minimale, aucun classement, pas d'usage en entretien annuel. Voir [22](22-mesure-et-amelioration-continue.md). |
| « Le code sera moins bon. » | Doute sur la qualité. | Test d'abord (P7), plancher de revue (P10), preuve par l'outil (P11), CI source de vérité (P14). Les métriques du pilote le vérifient. |
| « Je vais passer mon temps à relire des rapports inutiles. » | Peur du bruit. | Le taux de faux positifs est mesuré et a un seuil ; chaque faux positif récurrent corrige la doctrine (G6). |
| « Nos données vont fuiter. » | Inquiétude légitime. | Charte, politique de données, contrats validés, séparation lecture / action (P4), contenu lu traité comme donnée (P5). |
| « C'est une mode. » | Scepticisme. | Pilote mesuré, critères go / no-go écrits, possibilité réelle d'arrêter. |
| « Je n'ai pas le temps d'apprendre. » | Charge de travail. | Capacité réservée (10 à 20 %) validée par le sponsor. |

### 5.2 Communication

1. **Annonce par le sponsor** : pourquoi, ce qui change, ce qui ne change pas (l'humain signe), la règle éthique sur les métriques, le calendrier.
2. **Transparence sur le pilote** : critères go / no-go publiés à l'avance ; résultats publiés, **y compris les échecs**.
3. **Canal de discussion dédié** : questions, astuces, signalement de faux positifs.
4. **Lettre mensuelle courte** : nouveautés de la doctrine (changelog lisible), chiffres d'équipe agrégés, un exemple réussi, un piège évité.
5. **Associer les instances représentatives du personnel** lorsque des données d'activité sont collectées.

### 5.3 Formation

| Public | Format | Durée indicative | Contenu |
|---|---|---|---|
| Tout le monde | Sensibilisation | 2 heures | Charte, principes P1-P15, ce que l'IA fait et ne fait pas, confidentialité, injection de prompt. |
| Développeurs | Atelier pratique sur un dépôt d'exercice | 1 jour | Triage, TDD par tranches, self-review, lecture d'une matrice de couverture, traitement d'un fil de revue, footers de commit. Voir [07 — Guide pratique](07-guide-pratique-du-developpeur.md). |
| Architectes, tech leads | Atelier revue | ½ jour | Revue formelle, consolidation, composition des lots, qualification des findings. Voir [09 — Revue de code assistée](09-revue-de-code-assistee.md). |
| PO / BA | Atelier | ½ jour | Tickets exploitables, `story-writer`, `spec-writer`, validation des brouillons (P13). Voir [19 — Guide par rôle](19-guide-par-role.md). |
| Référents et mainteneurs | Formation approfondie | 1 à 2 jours | Écrire un agent et un skill, évaluations, gouvernance, dépannage. Voir [21](21-gouvernance-de-la-doctrine.md). |
| Nouveaux arrivants | Parcours intégré | Première semaine | [18 — Onboarding](18-onboarding.md). |

Conseils :

- Formez **juste avant** l'usage, pas trois mois avant.
- Utilisez un **dépôt d'exercice** avec des défauts plantés : l'apprenant voit la revue les trouver… ou les manquer.
- Montrez des **échecs** : une hallucination, un faux positif, une injection de prompt détectée. On apprend plus de ce que l'outil rate.

### 5.4 Les ambassadeurs (référents)

Un référent par équipe, avec **10 à 20 % de son temps** reconnu. Son rôle :

- premier niveau de support et d'entraide ;
- collecte des faux positifs et des demandes d'évolution de doctrine ;
- animation d'un court rituel d'équipe ;
- participation au comité de doctrine (voir [21](21-gouvernance-de-la-doctrine.md#2-les-rôles)) ;
- formation des nouveaux arrivants de l'équipe.

### 5.5 Rituels

| Rituel | Fréquence | Durée | Participants | Objet |
|---|---|---|---|---|
| Point du pilote | Hebdomadaire (pendant le pilote) | 30 min | Équipe pilote, référent, propriétaire de la doctrine | Faux positifs, ajustements rapides |
| Clinique IA | Hebdomadaire | 1 h, ouverte | Volontaires, référents | Questions, démonstrations, entraide |
| Rétrospective du dispositif | Mensuelle | 1 h | Référents, propriétaire, mainteneurs | Métriques, boucle G6 (voir [22](22-mesure-et-amelioration-continue.md#9-les-rituels)) |
| Démonstration | Trimestrielle | 30 min | Toute l'organisation technique | Un cas réel de bout en bout |
| Revue de ROI | Semestrielle | 1 h | Sponsor, propriétaire, managers | Coûts, bénéfices, décisions |

---

## 6. Budget et coûts

### 6.1 Les postes de coût

| Poste | Nature | Ordre de grandeur à estimer | Souvent oublié ? |
|---|---|---|---|
| **Licences** du harnais d'agents et des modèles | Fixe par siège ou forfait | Nombre de sièges × tarif ; prévoir les sièges des PO / BA et architectes | Non |
| **Consommation** des modèles (facturée à l'usage) | Variable | Mesurée pendant le pilote, par type d'activité : triage, implémentation, revue, campagne | Partiellement : les campagnes d'audit coûtent beaucoup plus qu'une revue |
| **Infrastructure** | Fixe ou variable | Hébergement de modèles, connecteurs (MCP), journalisation | Oui si hébergement interne |
| **Temps de formation** | Ponctuel | Nombre de personnes × jours de formation (§5.3) | Non |
| **Temps d'apprentissage** | Ponctuel | 10 à 20 % de capacité pendant les premières semaines de chaque équipe | **Oui** |
| **Temps de relecture humaine** | Récurrent | Lecture des plans, des diffs, des rapports | **Oui** : il ne disparaît pas, il se déplace |
| **Maintenance de la doctrine** | Récurrent | Propriétaire (0,2 à 0,5 ETP), mainteneurs, référents (0,1 à 0,2 ETP chacun) | **Oui** |
| **Évaluations** | Récurrent | Exécution des jeux d'évaluation à chaque publication de doctrine | Oui |
| **Juridique et sécurité** | Ponctuel puis récurrent | Analyse des contrats, analyse d'impact, revue annuelle | Oui |

### 6.2 Méthode d'estimation

1. **Pendant le pilote**, mesurez la consommation par activité (par PR revue, par story implémentée, par campagne).
2. **Projetez** : nombre d'équipes × volume mensuel de chaque activité × coût unitaire mesuré.
3. **Ajoutez les coûts humains** : formation, apprentissage, maintenance de la doctrine, référents.
4. **Ajoutez une marge** de 20 à 30 % : les usages croissent quand l'outil est apprécié.
5. **Fixez des plafonds** mensuels par équipe, avec une alerte à 80 %.

### 6.3 Exemple fil rouge (chiffres fictifs)

Exemplia prévoit d'étendre le dispositif à 4 équipes (24 développeurs, 4 PO / BA, 2 architectes). Le budget annuel est exprimé ici en **jours-personne** et en **unités de consommation** (une unité = le coût moyen mesuré d'une revue de PR pendant le pilote), pour ne pas dépendre d'un tarif.

| Poste | Hypothèse | Estimation |
|---|---|---|
| Formation | 30 personnes × 1,5 j en moyenne | 45 j |
| Apprentissage | 24 développeurs × 15 % × 6 semaines | ~108 j |
| Propriétaire de la doctrine | 0,3 ETP | ~65 j / an |
| Référents | 4 × 0,1 ETP | ~88 j / an |
| Consommation courante | 4 équipes × 60 PR / mois × 1,5 unité (self-review + revue) | 360 unités / mois |
| Campagnes | 4 audits de dépôt / an × 40 unités | 160 unités / an |
| Licences | 30 sièges | selon tarif négocié |

### 6.4 Maîtriser les coûts

- **Annonce du coût avant toute campagne** : les agents de campagne présentent leur plan et une estimation, puis attendent une confirmation explicite (P3).
- **Choisir le modèle selon la tâche** : un modèle rapide et économique pour le triage, un modèle plus puissant pour la revue de sécurité ou la coordination (voir [23](23-choisir-son-outillage.md)).
- **Contexte frais et ciblé** (P9) : un agent neuf avec un briefing précis consomme moins qu'une session interminable.
- **Garde-fous de campagne** : nombre limité de délégations en parallèle, rapports synthétiques, lecture ciblée.
- **Suivre la tendance** dans le tableau de bord d'équipe, sans jamais en faire un indicateur individuel.

---

## 7. Les risques du déploiement

| Risque | Signal d'alerte | Prévention | Réaction |
|---|---|---|---|
| **IA de l'ombre** (usages non autorisés) | Outils non listés vus dans les échanges ; comptes personnels | Charte, outils validés disponibles rapidement, sondage anonyme | Rappel de la charte ; comprendre le besoin non couvert et y répondre |
| **Fuite de données** | Secret ou donnée personnelle dans un prompt ou un ticket | Politique de données, coffre à secrets, filtres, formation | Procédure d'incident ; rotation du secret ; analyse de la cause |
| **Injection de prompt** | Ticket ou commentaire contenant des consignes adressées à un agent | Séparation lecture / action (P4), contenu lu traité comme donnée (P5), confirmations actives (G4) | Signaler comme anomalie ; ajouter le cas aux évaluations |
| **Baisse de qualité masquée** | Défauts échappés en hausse alors que la vitesse augmente | TDD (P7), plancher (P10), mesure des défauts échappés | Ralentir, analyser, renforcer le plancher |
| **Surcharge de relecture** | Rapports non lus, PR approuvées sans lecture | Seuil de faux positifs, rapports synthétiques, lots de correction | Réduire le périmètre des revues formelles ; corriger la doctrine |
| **Rejet par les équipes** | Usage en baisse, satisfaction faible | Volontariat, écoute, référents, preuve par le pilote | Rétrospective dédiée ; ajuster ou suspendre |
| **Dérive de la doctrine** | Copies locales éditées ; versions différentes selon les postes | Dépôt de doctrine, épinglage, en-tête « généré » (G1) | Re-synchroniser ; contrôle en CI de la version épinglée |
| **Conventions annoncées non outillées** | La doctrine cite un gate CI qui n'existe pas | G5 : chaque convention annoncée a son outil | Outiller ou retirer la règle |
| **Doctrine introuvable** | Faux positifs du type « aucune spec trouvée » | Fichier d'instructions du dépôt qui déclare les emplacements (G2) | Corriger le fichier d'instructions |
| **Auto-acceptation des commandes** | Commandes exécutées sans confirmation | Confirmations actives par défaut (G4) ; auto-acceptation ponctuelle et bornée | Rappel ; revoir la configuration distribuée |
| **Dérapage des coûts** | Consommation au-delà du plafond | Plafonds, annonce de coût des campagnes | Analyse par activité ; ajuster les modèles ou les usages |
| **Enfermement chez un fournisseur** | Doctrine écrite dans un format propriétaire | Doctrine en Markdown, projections multi-harnais (voir [23](23-choisir-son-outillage.md#10-éviter-lenfermement)) | Plan de réversibilité |
| **Surveillance individuelle** | Demande d'un indicateur par personne | Règle éthique écrite et validée par le sponsor | Refus motivé ; rappel public de la règle |
| **Érosion des compétences** | Juniors incapables d'expliquer le code qu'ils livrent | Validation humaine de chaque plan, revues pédagogiques, tickets sans IA | Ajuster le parcours des juniors |
| **Non-conformité réglementaire** | Nouvelle obligation non prise en compte | Veille juridique, revue annuelle | Mise en conformité prioritaire |
| **Pilote non représentatif** | Résultats excellents sur des tickets triés | Critères de sélection écrits, proportion de tickets « faciles » publiée | Prolonger sur des tickets plus représentatifs |

---

## 8. Plan type sur six mois

Ce plan suppose que les prérequis techniques sont réunis pour au moins une équipe. Dates fictives.

```mermaid
gantt
    title Plan type d'adoption sur six mois
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section Diagnostic
    Inventaire des usages et sondage       :d1, 2027-01-04, 10d
    Évaluation du socle et entretiens      :d2, 2027-01-04, 15d
    Rapport et go cadrage                  :milestone, m1, 2027-01-22, 0d

    section Cadrage
    Charte et politique de données         :c1, after m1, 15d
    Choix d'outillage et ADR               :c2, after m1, 15d
    Doctrine 0.1.0 et fichier d'instructions :c3, after m1, 20d
    Baseline des mesures                   :c4, after m1, 10d
    Formation de l'équipe pilote           :c5, after c3, 3d
    Go pilote                              :milestone, m2, after c5, 0d

    section Pilote
    Niveau 2 - triage et self-review       :p1, after m2, 14d
    Niveau 3 - tranches TDD et revue       :p2, after p1, 28d
    Stabilisation et mesures finales       :p3, after p2, 14d
    Rétrospective et doctrine 1.0.0        :p4, after p3, 5d
    Go extension                           :milestone, m3, after p4, 0d

    section Extension
    Vague 1 - deux équipes                 :e1, after m3, 30d
    Skills de stack et référents           :e2, after m3, 30d
    Bilan de vague                         :milestone, m4, after e1, 0d

    section Gouvernance continue
    Point hebdomadaire et clinique         :g1, after m2, 110d
    Rétrospectives mensuelles du dispositif :g2, after m2, 110d
```

**Légende** : chaque section correspond à une phase ; les losanges (jalons) sont des décisions go / no-go du sponsor ; la section « Gouvernance continue » court en parallèle à partir du démarrage du pilote.

| Mois | Jalons principaux | Niveau de maturité attendu |
|---|---|---|
| 1 | Diagnostic remis, go cadrage | 0 → 1 (constaté) |
| 2 | Charte publiée, outillage choisi, doctrine 0.1.0, baseline, go pilote | 1 |
| 3 | Pilote : triage et self-review en routine | 2 (équipe pilote) |
| 4 | Pilote : implémentation par tranches et revues formelles | 3 (équipe pilote) |
| 5 | Rétrospective, doctrine 1.0.0, go extension | 3 (équipe pilote) |
| 6 | Vague 1 d'extension, premiers référents, premier tableau de bord multi-équipes | 2 → 3 (vague 1) |

Après six mois : poursuite des vagues, mise en place complète de la gouvernance (niveau 4), puis de la boucle d'amélioration pilotée par les métriques (niveau 5), généralement entre le 9ᵉ et le 18ᵉ mois.

---

## 9. Adapter à votre contexte

### 9.1 Points de variation selon le type d'organisation

| Contexte | Ce qui change | Recommandations |
|---|---|---|
| **Startup / petite structure** (< 30 développeurs) | Peu de process, décisions rapides, socle parfois fragile, budget serré. | Fusionner diagnostic et cadrage (3 semaines) ; pilote sur toute l'équipe ; propriétaire de la doctrine à temps partiel ; investir d'abord dans la CI et les tests ; ne pas sauter la charte, même courte. Gouvernance légère : un mainteneur, revue par PR, changelog. |
| **Grand groupe** | Nombreuses équipes, stacks variées, achats et juridique longs, plusieurs niveaux de décision. | Anticiper les achats et le juridique dès le diagnostic ; un pilote par grande famille de stack ; comité de doctrine formel ; doctrine centrale + skills de stack par communauté ; extension par vagues de 2 à 3 équipes ; budget par direction. |
| **Secteur régulé** (finance, santé, secteur public, défense…) | Exigences de traçabilité, localisation des données, audits externes, obligations du règlement européen sur l'IA, homologations. | Allonger le cadrage (6 à 8 semaines) ; analyse d'impact sur la protection des données ; journalisation exhaustive des actions d'agents ; modèles hébergés dans un périmètre maîtrisé ; registre des décisions de doctrine auditable ; aucune donnée de production dans les prompts ; validation de la sécurité à chaque version majeure de doctrine. |
| **Sous-traitance / prestation** | Le code appartient au client ; ses règles priment ; plusieurs clients aux politiques différentes. | Obtenir l'**accord écrit du client** avant tout usage sur son code ; vérifier les clauses de propriété intellectuelle et de confidentialité ; une configuration (outils, modèles, connecteurs) **par client** ; respecter la doctrine du client s'il en a une (P12), sinon proposer la vôtre en annexe du contrat ; ne jamais mutualiser de contexte entre clients ; transparence sur la part assistée par IA si le contrat l'exige. |
| **Éditeur de logiciel avec plusieurs produits** | Portefeuille de dépôts, coutures entre produits. | Pilote sur un produit, extension produit par produit ; `portfolio-audit` dès le niveau 4 pour les coutures inter-dépôts. |
| **Équipes réparties / externalisées** | Fuseaux horaires, plusieurs entités juridiques. | Doctrine écrite et distribuée (G1) plus importante encore ; référents dans chaque site ; formation enregistrée. |

### 9.2 Décisions à prendre et à documenter

| Décision | Options | Recommandation par défaut |
|---|---|---|
| Rythme | Big bang / pilote puis vagues / adoption libre | Pilote puis vagues |
| Durée du pilote | 4 / 6-8 / 12 semaines | 6 à 8 semaines |
| Niveau visé à 12 mois | 2 / 3 / 4 | 3 partout, 4 pour la gouvernance |
| Mesure de comparaison | Avant / après, équipe témoin, par type de ticket | Avant / après par type de ticket |
| Statut des référents | Bénévole / temps alloué / rôle formel | Temps alloué (10 à 20 %) |
| Revue IA déclenchée en CI | Non / optionnelle non publiante / obligatoire | Non au départ ; optionnelle non publiante au niveau 4, après évaluation |
| Financement | Central / par équipe / mixte | Central pendant le pilote et l'extension, puis mixte |

---

## 10. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) : les principes P1-P15 et G1-G6 cités ici.
- [03 — Architecture de référence](03-architecture-de-reference.md) : les briques du dispositif à installer.
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) : le cadre juridique et les parades.
- [15 — Mise en place technique](15-mise-en-place-technique.md) : l'installation pas à pas.
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md) : les pièges à connaître avant de commencer.
- [18 — Onboarding](18-onboarding.md) et [19 — Guide par rôle](19-guide-par-role.md) : les parcours de formation.
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md) : rôles, dépôt de doctrine, processus d'évolution.
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md) : indicateurs, tableau de bord, ROI.
- [23 — Choisir son outillage](23-choisir-son-outillage.md) : grille de choix et matrice pondérée.
- [24 — Méthodologies de référence](24-methodologies-de-reference.md) : méthodes publiques à adopter, combiner ou emprunter, et à quel niveau de maturité.
- Modèles : [charte d'usage](modeles/modele-charte-usage-ia.md), [rétrospective du pilote](modeles/modele-retrospective-pilote.md), [registre de doctrine](modeles/modele-registre-doctrine.md), [fichier d'instructions du dépôt](modeles/modele-fichier-instructions-depot.md).

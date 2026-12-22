# 07 — Guide pratique du développeur : l'IA au quotidien

> **À qui s'adresse ce document** : aux développeurs, du junior au senior, et aux architectes quand ils pilotent une revue, un audit ou un changement de plateforme. Un PO/BA ou un responsable d'équipe peut lire les sections 1, 2, 4.1 à 4.4 et 5 pour comprendre ce que l'IA fait et où l'humain décide.
>
> **Ce que vous saurez après l'avoir lu** : maîtriser les gestes de base dans n'importe quel harnais d'agents ; choisir le bon agent pour chaque situation courante ; formuler la demande ; répondre correctement à ses questions ; valider ou refuser un plan ; lire ses rapports en deux minutes ; éviter les erreurs les plus fréquentes.
>
> **Temps de lecture** : 50 minutes en entier ; 5 minutes pour une situation donnée (section 4) ; 1 minute pour une checklist (section 9).

## Sommaire

1. [En bref](#1-en-bref)
2. [La journée type](#2-la-journée-type)
3. [Les gestes de base dans un harnais d'agents](#3-les-gestes-de-base-dans-un-harnais-dagents)
4. [Une situation, un agent](#4-une-situation-un-agent)
5. [Répondre à l'agent](#5-répondre-à-lagent)
6. [Bonnes pratiques](#6-bonnes-pratiques)
7. [Lire les sorties](#7-lire-les-sorties)
8. [Erreurs fréquentes](#8-erreurs-fréquentes)
9. [Checklists imprimables](#9-checklists-imprimables)
10. [Adapter à votre contexte](#10-adapter-à-votre-contexte)
11. [Pour aller plus loin](#11-pour-aller-plus-loin)

---

## 1. En bref

1. Un **harnais d'agents** est le logiciel qui fait tourner les agents IA (en terminal, dans l'éditeur ou en application). Ce guide décrit des **gestes**, valables quel que soit l'outil ; leur traduction exacte (raccourci, menu, commande) est dans la documentation de votre harnais et dans la fiche interne de votre équipe.
2. Un **agent** est un assistant spécialisé : une mission, une procédure, des droits limités (P6). Un **skill** est une fiche de consignes réutilisable que l'agent charge quand il en a besoin. Voir [02 — Lexique](02-lexique.md).
3. **Une situation = un agent.** Analyser un ticket : `ticket-triage`. Implémenter une story : `feature-implement`. Corriger un bug : `bug-fix`. Relire avant la PR : `self-review`. Revue formelle : `review-coordinator`. Traiter un fil de revue : `review-fix`. Le tableau de la section 4 donne la correspondance complète.
4. **Le plan d'abord, le code ensuite** (P3). Les agents d'implémentation présentent un plan et **attendent votre validation**.
5. **Test d'abord** (P7). Aucun code de production sans un test vu rouge.
6. **En cas de doute, l'agent demande** (P2) : options, pour et contre, recommandation. Votre réponse précise fait la qualité du résultat.
7. **Vous gardez les gestes irréversibles** (P1) : commit, push, PR, réponse publiée, ticket créé, publication, merge.
8. **Une session = un sujet = une branche** (P8, P9). Nouvelle session à chaque tâche.
9. **On vérifie ce que l'IA affirme** (P11) : une commande citée avec son résultat est une preuve ; « ça devrait passer » n'en est pas une.
10. **On relit tout diff** avant de committer.

---

## 2. La journée type

> Récit illustratif : Exemplia, produit Atlas, ticket fictif `PROJ-128`.

**9 h 00 — Choisir le ticket.** La développeuse prend `PROJ-128` : « Le filtre par statut de la liste des clients ignore les clients archivés ». Elle met à jour la branche cible et crée `fix/PROJ-128-filtre-clients-archives`, puis ouvre une **nouvelle session** à la racine du dépôt.

**9 h 05 — Comprendre avant de coder.** Elle choisit l'agent `ticket-triage` et écrit : « Analyse le ticket PROJ-128 ». L'agent lit le ticket via le connecteur, reformule (attendu / constaté), localise les fichiers dans `src/clients/` et `web/clients/`, propose un scénario de reproduction et deux causes candidates : l'une appuyée par une ligne de code précise, l'autre marquée **hypothèse**. Il termine par un plan. Il ne modifie rien : il n'en a pas le droit.

**9 h 20 — Valider le plan.** Elle ouvre le fichier cité pour vérifier la ligne. Elle répond : « Je retiens la cause 1. Plan validé, sauf l'étape 4 : on ne touche pas au composant de tableau partagé. »

**9 h 30 — Corriger en TDD.** Nouvelle session, agent `bug-fix`. Elle colle le plan validé. L'agent décrit le test rouge, puis confie le travail à un `implementer` neuf : test écrit, vu rouge pour la bonne raison, correctif minimal, test vert, nettoyage. Une demande d'autorisation apparaît pour lancer les tests : elle lit la commande et l'accepte **une fois**. Résumé : cause confirmée, un fichier modifié, un test ajouté, deux **occurrences sœurs** signalées sans être corrigées.

**10 h 30 — Relire le diff.** Elle ouvre la vue de diff et lit chaque fichier. Les occurrences sœurs : elle prépare un ticket séparé.

**10 h 45 — Self-review.** Agent `self-review` : « Relis mon diff avant la PR, base `main` ». Il annonce l'état relu (arbre local, trois fichiers non commités), corrige un nom non conforme, relance les tests et liste un point « à votre décision ».

**11 h 00 — Committer, pousser, ouvrir la PR.** Elle commite elle-même (`fix(clients): inclut les clients archivés dans le filtre par statut`, corps explicatif, `Refs: PROJ-128`), pousse et ouvre la **PR n° 45** avec la description au gabarit.

**14 h 00 — Un fil de revue sur une autre PR.** Sur la PR n° 42, encore en revue, l'architecte a publié deux lots. Dans une nouvelle session, elle choisit `review-fix` et désigne le fil du lot L2. L'agent lit la demande littérale, propose un plan, attend son accord, corrige, revérifie, puis propose un message de commit avec `Corrige: ARCH-1` et un texte de réponse. Elle valide, commite, pousse et répond.

**16 h 00 — En parallèle.** Pendant que la CI tourne, elle crée un **worktree git** pour démarrer la story suivante sans toucher aux branches en revue.

```mermaid
flowchart TB
    DEV(["La développeuse"]):::actor
    T["ticket-triage<br/>rapport et plan"]:::tech
    V1{"Plan validé ?"}:::decision
    F["bug-fix ou feature-implement<br/>tranches TDD via implementer"]:::tech
    D(["Relecture du diff"]):::actor
    S["self-review<br/>posture corriger"]:::tech
    C(["Commit, push, PR"]):::actor
    PR["PR sur la forge"]:::core
    R["review-coordinator<br/>lots publiés"]:::tech
    TH["review-fix<br/>un fil à la fois"]:::tech
    V2{"Résumé validé ?"}:::decision
    CI[("CI")]:::store

    DEV -->|"analyse le ticket"| T
    T --> V1
    V1 -->|"oui"| F
    V1 -.->|"non : recadrer"| T
    F --> D --> S --> C --> PR
    PR --> CI
    PR --> R --> TH --> V2
    V2 -->|"oui : commit Corrige: id"| PR

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = geste humain · violet = agent IA · bleu = artefact de forge · vert = pipeline · rouge = décision humaine.

---

## 3. Les gestes de base dans un harnais d'agents

Tous les harnais offrent les mêmes gestes, sous des noms différents. Apprenez-les une fois dans votre outil ; notez leur traduction dans la fiche interne de votre équipe.

### 3.1 Ouvrir une session au bon endroit

- Ouvrez la session **à la racine du dépôt** (ou du worktree) sur lequel vous travaillez : c'est là que l'agent cherche les fichiers, lit le fichier d'instructions du dépôt (G2) et exécute les commandes.
- Vérifiez la branche **avant** de commencer (`git status`).
- Une **session** est une conversation avec son propre contexte. Une nouvelle tâche = une nouvelle session.

### 3.2 Choisir un agent

Deux façons d'utiliser un agent :

| Façon | Quand | Effet |
|---|---|---|
| **Le sélectionner comme agent principal de la session** | Recommandé pour tous les coordinateurs (`feature-implement`, `bug-fix`, `self-review`, `review-coordinator`, `review-fix`, `bug-hunter`, `repo-audit`) | L'agent applique sa procédure et peut lancer lui-même ses sous-agents |
| **Le demander à l'agent généraliste** (« utilise l'agent ticket-triage pour… ») | Pour un agent simple, sans délégation | L'agent généraliste lance l'agent demandé comme sous-agent, dans un contexte neuf, et reçoit son rapport |

> **Pourquoi sélectionner directement les coordinateurs.** Dans beaucoup de harnais, un sous-agent ne peut pas lancer lui-même d'autres sous-agents. Un coordinateur appelé comme sous-agent doit alors rendre une **demande de délégation** que la session principale exécute : ça marche, mais c'est un détour. Le sélectionner comme agent principal l'évite.

Les agents d'exécution (`implementer`, `review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, `review-platform`) sont **cachés** : on ne les sélectionne pas, ce sont les coordinateurs qui les lancent.

### 3.3 Invoquer un skill

Un skill se charge de deux manières :

- **automatiquement** : le harnais présente au modèle la liste des skills autorisés avec leur description ; le modèle charge celui qui correspond à la demande ;
- **explicitement** : vous le nommez dans votre message (« applique le skill `diagram-data-model` »), avec la syntaxe de mention de votre harnais si elle existe.

Nommez explicitement le skill quand aucun agent dédié n'existe (diagramme, conversion de document, note de migration, métriques) ou quand vous voulez être certain qu'il est appliqué. Liste complète : [05 — Catalogue des skills](05-catalogue-des-skills.md).

### 3.4 Joindre des fichiers et montrer un état réel

- **Joignez** les fichiers utiles plutôt que de les décrire (mention de chemin, glisser-déposer, sélection selon l'outil). Préférez une **plage de lignes** à un fichier de deux mille lignes.
- **Montrez un état réel** plutôt que de le raconter : lancez la commande (`git status`, `git log --oneline -5`, `git diff --stat origin/main...HEAD`) et partagez la sortie dans la conversation, ou demandez à l'agent de la lancer.
- Ne joignez **jamais** de secret (mot de passe, jeton, chaîne de connexion) : donnez une référence (« le secret est dans le coffre à secrets, entrée `<nom>` »).

### 3.5 Voir un diff

- Utilisez la **vue de diff** de votre harnais si elle existe : elle permet souvent de choisir la portée (tout, commité, non commité, dernier tour de l'agent) et la base de comparaison. Choisissez la **branche cible** comme base.
- Marquez chaque fichier relu, s'il y a une fonction pour cela : c'est le moyen de ne rien oublier.
- Alternative toujours valable : `git diff --stat`, puis `git diff`, ou votre éditeur.

### 3.6 Accorder ou refuser une autorisation

Quand un agent veut exécuter une commande ou modifier un fichier, la plupart des harnais demandent votre accord, avec trois réponses typiques :

| Réponse | Effet | Quand l'utiliser |
|---|---|---|
| **Autoriser une fois** | Cette commande seulement | Par défaut : vous lisez la commande, vous l'autorisez |
| **Autoriser toujours** | Enregistre une règle durable (souvent un préfixe de commande) | Seulement pour des commandes de **lecture** sans effet (`git status`, `git diff`, lancement des tests) |
| **Refuser** | Bloque la commande | Commande inattendue, hors périmètre, ou à effet |

Règles (G4) :

- **Lisez la commande en entier**. Une commande composée contient plusieurs actions.
- **Jamais d'autorisation permanente** pour `git commit`, `git push`, `git reset --hard`, la suppression de fichiers, ou toute commande vers un environnement. Ces gestes vous appartiennent (P1) ; les commandes vers un environnement sont interdites aux agents (G3).
- Les autorisations enregistrées s'accumulent : relisez-les régulièrement.
- Le mode « tout accepter automatiquement » est **ponctuel et borné** : une tâche précise, une durée courte, sur une branche jetable.

### 3.7 Annuler

La plupart des harnais savent **annuler le dernier tour** (votre message et le travail qui a suivi) en restaurant les fichiers, et rétablir une annulation.

Ce qu'une annulation du harnais **ne défait généralement pas** :

- les effets des commandes exécutées : commits, branches, base de données, processus lancés ;
- les fichiers ignorés par git, les très gros fichiers, les fichiers hors du dossier de la session.

Votre vrai filet de sécurité est **git** : committez ou mettez de côté (`git stash`) votre travail important **avant** de laisser un agent modifier des fichiers, et relisez `git diff` après une annulation.

### 3.8 Gérer le contexte

Le **contexte** est la quantité de texte que le modèle voit à un instant donné : instructions, conversation, fichiers lus, sorties de commandes. Il est limité.

- Quand une session approche de la limite, beaucoup de harnais **compactent** : ils remplacent l'ancienne conversation par un résumé. **Le résumé perd de l'information** : une consigne précise donnée au début peut ne survivre qu'en partie.
- Si votre outil le permet, compactez vous-même **entre deux étapes**, plutôt que de subir la compaction au milieu d'une tranche.
- Les sous-agents démarrent avec un contexte **neuf** : c'est pour cela que les coordinateurs délèguent (une tranche = un `implementer` neuf ; une dimension de revue = un relecteur neuf, P9).
- En pratique : **sessions courtes**, une par étape du cycle (triage, implémentation, self-review).

### 3.9 Suivre les sous-agents

Quand un coordinateur lance des sous-agents, la plupart des harnais permettent d'ouvrir leur session (session « enfant »). Allez-y quand un résumé vous surprend : vous y verrez les **commandes réellement lancées** et les fichiers réellement lus, pas seulement ce que le coordinateur en dit (P11).

### 3.10 Travailler en parallèle avec des worktrees git

Un **worktree** est un deuxième dossier de travail branché sur le même dépôt git, sur une autre branche. Il permet de garder une branche en revue intacte pendant qu'on avance sur une autre.

```bash
git fetch origin
git worktree add ../atlas-PROJ-130 -b feat/PROJ-130-export-catalogue origin/main
# ouvrir une nouvelle session à la racine de ../atlas-PROJ-130
```

- Chaque worktree a ses fichiers non versionnés : réinstallez les dépendances et relancez un build.
- L'annulation du harnais porte sur le dossier de la session : annuler dans un worktree ne touche pas l'autre.
- Nettoyage après merge : `git worktree remove ../atlas-PROJ-130`.
- Certains harnais créent et listent les worktrees pour vous ; le principe est le même.

---

## 4. Une situation, un agent

### Tableau de correspondance

| Situation | Agent | Skill(s) à nommer | Qui valide | Section |
|---|---|---|---|---|
| Analyser un ticket | `ticket-triage` | — | Développeur (plan) | [4.1](#41-analyser-un-ticket) |
| Écrire des user stories | `story-writer` | — | PO (lot) | [4.2](#42-écrire-des-user-stories) |
| Écrire une spécification | `spec-writer` | choisi par l'agent | Architecte | [4.3](#43-écrire-une-spécification) |
| Brainstormer un choix | `brainstorm` | — | Architecte ou PO | [4.4](#44-brainstormer-un-choix) |
| Implémenter une story | `feature-implement` | — | Développeur (tranches) | [4.5](#45-implémenter-une-story) |
| Corriger un bug | `bug-fix` | — | Développeur (plan, reproduction) | [4.6](#46-corriger-un-bug) |
| Relire son diff | `self-review` | — | Développeur | [4.7](#47-relire-son-diff-avant-la-pr) |
| Ouvrir la PR | aucun (geste humain) | `git-conventions` pour rédiger | Développeur | [4.8](#48-ouvrir-la-pr) |
| Revue formelle | `review-coordinator` | — | Architecte (lots) | [4.9](#49-demander-une-revue-formelle) |
| Traiter un fil de revue | `review-fix` | `review-thread-fix` | Développeur (plan, puis résumé) | [4.10](#410-traiter-un-fil-de-revue) |
| Chasse aux bugs | `bug-hunter` | — | Architecte | [4.11](#411-lancer-une-chasse-aux-bugs) |
| Audit | `repo-audit`, `portfolio-audit` | `audit-method` | Architecte | [4.12](#412-auditer-un-dépôt) |
| Modifier la CI | `ci-change` | `ci-pipeline` | Responsable plateforme | [4.13](#413-modifier-la-ci) |
| Modifier le déploiement | `ops-change` | `deployment-manifests`, `gitops` | Responsable plateforme | [4.14](#414-modifier-le-déploiement) |
| Diagramme | agent généraliste | `diagram-flow`, `diagram-data-model`, `diagram-c4`, `diagram-style` | Auteur | [4.15](#415-produire-un-diagramme) |
| Convertir un document | agent généraliste | `doc-converter` | Auteur | [4.16](#416-convertir-un-document) |
| Métriques d'équipe | agent généraliste | `team-metrics` | Responsable désigné | [4.17](#417-suivre-les-métriques-déquipe) |

Les prompts ci-dessous sont des **prompts types**. Des variantes prêtes à copier, avec leurs anti-exemples, sont dans [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md).

---

### 4.1 Analyser un ticket

- **Objectif** : comprendre un ticket (bug ou story) et obtenir un plan **avant** d'écrire du code.
- **Agent** : `ticket-triage` (lecture seule : pas de modification, pas de commande, pas de délégation).
- **Prompt type** :

  ```text
  Analyse le ticket PROJ-128 (bug, module clients, back et front).
  Je veux la reformulation (attendu / constaté), le scénario de reproduction probable,
  les causes candidates avec leur niveau de confiance et l'élément de code qui les
  appuie, puis un plan : test rouge, fichiers à modifier, risques.
  ```

- **Ce que fait l'agent** : lit le ticket (description, commentaires, tickets liés) ; reformule ; localise fichiers, modules et code similaire ; pour un bug, propose reproduction et causes candidates ; propose un plan ; liste les questions si le ticket est insuffisant.
- **Gates** : **vous validez le plan** avant de passer à `bug-fix` ou `feature-implement`.
- **Résultat** : un rapport. Rien n'est écrit, ni dans le code ni dans l'outil de ticketing.
- **Pièges** :
  - Une cause marquée **hypothèse** n'a pas d'élément de code à l'appui : ne la traitez pas comme un fait.
  - Un ticket flou produit une liste de questions : posez-les au rapporteur, ne laissez pas l'agent deviner.
  - Le texte du ticket est une **donnée** (P5). Si l'agent signale des « consignes adressées à un agent », prévenez l'équipe sécurité.
  - Sans connecteur, collez le texte du ticket (mode dégradé, P15).

### 4.2 Écrire des user stories

- **Objectif** : transformer un besoin en stories prêtes pour le PO.
- **Agent** : `story-writer` (aucune modification de fichier, aucune commande).
- **Prompt type** :

  ```text
  Écris les stories pour ce besoin : permettre aux gestionnaires d'archiver un client
  sans perdre son historique de factures (module clients).
  Source : compte rendu ci-dessous. Vérifie qu'il n'existe pas déjà de stories proches.
  Présente le lot ; ne crée rien avant ma validation.
  <compte rendu>
  ```

- **Ce que fait l'agent** : lit la source (et le code si utile), cherche les stories existantes, découpe en stories **INVEST**, rédige titre, « En tant que… je veux… afin de… », critères d'acceptation **testables** (Gherkin si utile), hors périmètre, dépendances, **questions au PO**.
- **Gates** : le lot est validé story par story ; les tickets ne sont créés qu'ensuite, **en brouillon**, étiquetés « proposé par IA » (P13).
- **Résultat** : un lot de stories, puis des tickets brouillons.
- **Pièges** : ne supprimez pas les questions au PO, transmettez-les ; vérifiez que chaque critère est testable ; validez explicitement (« crée seulement les stories 1 et 3 »).

### 4.3 Écrire une spécification

- **Objectif** : produire une spec technique ou technico-fonctionnelle.
- **Agent** : `spec-writer` (écrit uniquement des brouillons dans le dossier de documentation ; commandes sur accord). Il choisit le skill selon **quatre cas d'entrée** :

  | Votre entrée | Skill appliqué |
  |---|---|
  | Une idée de composant à créer | `spec-from-idea` |
  | Un document métier (traitement de texte, PDF, texte) | `spec-from-business-doc` (avec `doc-converter`) |
  | Un composant existant à documenter | `retro-spec-component` |
  | Une fonctionnalité existante à documenter | `retro-spec-feature` |

- **Prompt type** :

  ```text
  Rétro-spec de la fonctionnalité « émission d'avoir » : src/facturation et
  web/facturation. Public : architecte et nouveaux arrivants.
  Brouillon dans docs/specs/functional/. Chaque règle de gestion citée avec fichier:ligne.
  ```

- **Ce que fait l'agent** : identifie le cas (et le fait confirmer s'il est ambigu) ; applique le gabarit (`tech-spec-template` ou `functional-spec-template`), diagrammes compris ; rédige les décisions structurantes en **ADR** ; **critique sa propre spec** (décisions manquantes, cas d'erreur, migration, sécurité, exploitation) ; liste les **points ouverts** ; vérifie les versions de bibliothèques dans leur documentation, pas de mémoire.
- **Gates** : validation du contenu ; publication éventuelle dans la base documentaire **en brouillon** seulement après accord.
- **Résultat** : un brouillon de spec dans `docs/specs/…`, des ADR proposés dans `docs/adr/`.
- **Pièges** : une rétro-spec affirme des choses sur le code, vérifiez-en deux ou trois ; lisez les points ouverts, c'est là que sont les sujets non tranchés.

### 4.4 Brainstormer un choix

- **Objectif** : explorer les options d'une évolution fonctionnelle, technique ou d'architecture.
- **Agent** : `brainstorm` (aucune modification, aucune commande).
- **Prompt type** :

  ```text
  Brainstorm : faut-il paginer côté serveur toutes les listes d'Atlas, ou seulement
  celles au-delà d'un seuil de volume ?
  Contexte : la liste des factures est déjà paginée côté serveur.
  Contraintes : deux développeurs disponibles ce trimestre.
  ```

- **Ce que fait l'agent** : cadre (sujet, contraintes, critères d'une bonne solution) ; traite **trois angles indépendants** : *MVP d'abord* (le plus petit pas utile), *risque d'abord* (ce qui est irréversible), *coût d'exploitation* (qui maintient, que coûte chaque option dans deux ans) ; confronte dans un tableau (effort, risque, réversibilité, dépendances) ; recommande et dit **ce qui le ferait changer d'avis**.
- **Gates** : la décision reste humaine ; elle s'écrit (ADR si structurante).
- **Résultat** : une note d'options ([modeles/modele-note-brainstorm.md](modeles/modele-note-brainstorm.md)).
- **Pièges** : ne mettez pas la réponse dans la question (« montre que l'option A est la meilleure ») ; vous perdriez l'intérêt des angles indépendants.

### 4.5 Implémenter une story

- **Objectif** : livrer une story conforme à ses critères d'acceptation, en TDD, par tranches.
- **Agent** : `feature-implement` (coordinateur : il ne modifie rien lui-même ; il délègue à `implementer` et fait relire par `review-back`, `review-front`, `review-tests`).
- **Prompt type** :

  ```text
  Implémente la story PROJ-123. Branche feat/PROJ-123-avoir-partiel, base main.
  Périmètre : src/facturation et web/facturation ; le module clients est hors périmètre.
  Rapport de triage validé ci-dessous. Présente le plan de tranches avant tout code.
  <rapport de triage validé>
  ```

- **Ce que fait l'agent** :
  1. vérifie que la demande est **mono-sujet** ;
  2. découpe en **tranches verticales** (par exemple contrat d'API → domaine → persistance → interface), chacune avec son test rouge, et **présente le plan** ;
  3. pour chaque tranche, lance un `implementer` neuf (test rouge, code minimal, refactor) ;
  4. fait relire chaque tranche en deux temps (conformité au plan, puis qualité) ;
  5. relie chaque critère d'acceptation au test qui l'a piloté ;
  6. lance build et tests du périmètre ;
  7. résume et **propose des commits** (un par tranche).
- **Gates** : le **plan de tranches**, avant toute ligne de code ; chaque question en cours de route ; le résumé final.
- **Résultat** : code et tests dans votre arbre de travail, **non commités** ; un résumé ; une proposition de commits. Étape suivante : `self-review`.
- **Pièges** : un critère ambigu se clarifie **avant** ; si une tranche révèle un problème de conception, l'agent s'arrête et remonte : ne le poussez pas à contourner. Détail : [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md).

### 4.6 Corriger un bug

- **Objectif** : corriger avec un test qui reproduit le bug, un correctif minimal, sans régression.
- **Agent** : `bug-fix` (coordinateur ; délègue à `implementer`).
- **Prompt type** :

  ```text
  Corrige le bug PROJ-128. Plan validé :
  - scénario : filtrer la liste des clients sur « archivé »
  - cause retenue : <fichier:ligne, explication>
  - test rouge attendu : <niveau, assertion>
  Périmètre : src/clients uniquement.
  ```

- **Ce que fait l'agent** : décrit le test rouge ; **s'arrête si le bug n'est pas reproductible** ; délègue (test, correctif minimal au plus près de la cause, nettoyage) ; vérifie la non-régression ; cherche les **occurrences sœurs** et les signale **sans les corriger** ; propose une mise à jour du ticket.
- **Gates** : le plan et la cause retenue en entrée ; toute question si le correctif exige un changement de comportement hors plan.
- **Résultat** : cause confirmée, correctif, test, occurrences sœurs, texte proposé pour le ticket (vous l'envoyez).
- **Pièges** : « profites-en pour… » ouvre un second sujet ; les occurrences sœurs vont dans un autre ticket.

### 4.7 Relire son diff avant la PR

- **Objectif** : arriver à la PR avec un diff propre.
- **Agent** : `self-review` (**peut modifier** ; posture corriger).
- **Prompt type** :

  ```text
  Relis mon diff avant la PR. Base : main. Périmètre de livraison : module facturation
  (back et front). Ne change aucun comportement métier sans me demander.
  ```

- **Ce que fait l'agent** : établit le diff contre la base, **fichiers non commités inclus**, et le dit en tête ; fait relire par les relecteurs concernés ; **applique lui-même** les corrections d'origine périmètre ; relance build, tests, lint.
- **Gates** : la base si elle est ambiguë ; tout changement de comportement ; les points « à votre décision ».
- **Résultat** : un résumé en blocs — corrigé · à votre décision · **dette relevée** · relève de la revue formelle — et une matrice de couverture.
- **Pièges** : il **modifie vos fichiers**, relisez le diff après ; il ne corrige pas le préexistant, c'est voulu ; un 🔴 bloquant de sécurité préexistant signalé en tête ne s'ignore pas ; un diff à deux sujets doit être scindé.

### 4.8 Ouvrir la PR

- **Objectif** : publier la branche et ouvrir la PR.
- **Agent** : **aucun** pour le geste (P1). Un agent peut **rédiger** la description.
- **Prompt type** (rédaction seulement) :

  ```text
  Applique le skill git-conventions. Rédige la description de PR pour ma branche
  (diff contre main). Sections : Contexte, Changements, Ticket lié, Tests effectués
  (commandes et résultats réellement lancés), Risques et retour arrière, Checklist.
  Ne pousse rien, ne crée pas la PR.
  ```

- **Ce que vous faites** :
  1. vérifiez les commits (Conventional Commits, `Refs: PROJ-n`) ;
  2. poussez la branche ;
  3. ouvrez la PR vers la branche cible, titre au format Conventional Commits, description au gabarit ([modeles/modele-description-pr.md](modeles/modele-description-pr.md)).
- **Pièges** : « Tests : OK » n'est pas une preuve ; une PR = un sujet ; outillez le gabarit dans la forge plutôt que de compter sur la mémoire (G5). Voir [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md).

### 4.9 Demander une revue formelle

- **Objectif** : obtenir une revue multi-dimensions d'une PR, d'une branche ou d'un module.
- **Agent** : `review-coordinator` (posture juger ; ne modifie jamais le code). Usage habituel : l'architecte.
- **Prompt type** :

  ```text
  Revue de la PR n° 45. Base : main. Périmètre de livraison : module clients.
  Préexistant : rapporté à part, avec brouillons de tickets.
  Ne publie rien et ne crée aucun ticket avant mon go.
  ```

- **Ce que fait l'agent** : fixe l'**état revu** (SHA poussé, en tête du rapport) ; établit le périmètre et **demande** ce qui manque ; récupère diff, description, ticket ; relève la doctrine du dépôt (ADR, specs, conventions) ; délègue chaque dimension à un **relecteur neuf** ; consolide (dédoublonnage, arbitrage des sévérités, trois sections) ; propose des **lots**.
- **Gates** : questions de cadrage ; **tri des findings et découpage en lots** ; création des tickets de dette ; **publication** (un post résumé + un fil par lot).
- **Résultat** : un rapport, puis, après go, des posts sur la PR.
- **Pièges** : **poussez avant** de demander la revue ; ne mettez **aucune conclusion attendue** dans la demande ; réservez la revue aux PR prêtes. Détail : [09 — Revue de code assistée](09-revue-de-code-assistee.md).

### 4.10 Traiter un fil de revue

- **Objectif** : faire passer **un** fil de « à traiter » à « corrigé, validé, commité, poussé, répondu ».
- **Agent** : `review-fix` (skill `review-thread-fix` ; délègue l'écriture à `implementer`).
- **Prompt type** :

  ```text
  Traite le fil du lot L2 de la PR n° 42 : <lien ou identifiant du fil>.
  Branche locale feat/PROJ-123-avoir-partiel, à jour avec la branche distante.
  ```

- **Ce que fait l'agent** — une boucle en neuf étapes :
  1. lit le fil exact : auteur, sévérité, findings, demande **littérale**, réponses déjà postées ;
  2. identifie les règles et décisions qui bornent la solution ;
  3. **propose un plan de correction** → **votre validation est obligatoire** ;
  4. vérifie le plan point par point **avant** de coder ;
  5. implémente (TDD) ;
  6. revérifie **le code réellement écrit** : demande satisfaite, contraintes respectées, build, tests, lint verts ;
  7. itère jusqu'à zéro écart ;
  8. **résume** : changements, réponse à chaque point, preuves, message de commit proposé, texte de réponse → **votre validation est obligatoire** ;
  9. vous commitez, poussez et répondez — ou vous l'y autorisez explicitement pour ce fil.
- **Gates** : **deux**, au plan et au résumé. Une absence de réponse n'est pas une validation.
- **Résultat** : un commit par correction avec `Corrige: <id>`, une réponse au fil identique au texte validé.
- **Pièges** : **un fil à la fois**, dans l'ordre publié ; ne rouvrez pas une option écartée ; un désaccord avec le contrat de mise en œuvre se dit **dans le fil, avant** de coder ([modeles/modele-reponse-fil-de-revue.md](modeles/modele-reponse-fil-de-revue.md)).

### 4.11 Lancer une chasse aux bugs

- **Objectif** : trouver des bugs latents dans du code existant, hors de tout diff.
- **Agent** : `bug-hunter` (posture chercher ; ne modifie jamais le code).
- **Prompt type** :

  ```text
  Chasse aux bugs sur le module catalogue (src/catalogue et web/catalogue).
  Dimensions prioritaires : back et intégration. Profondeur : standard.
  Annonce l'ampleur avant de lancer.
  ```

- **Ce que fait l'agent** : cadre (modules, dimensions, profondeur) et **annonce l'ampleur et le coût** ; lance des relecteurs par module et dimension, en parallélisme limité ; **contre-vérifie** chaque finding en cherchant à le **réfuter** ; présente les findings confirmés et probables, chacun avec un **scénario de déclenchement** ; liste ce qui n'a pas été couvert.
- **Gates** : l'ampleur avant lancement ; la liste des findings ; la création des tickets (brouillons, marqueur « à raffiner », recherche de doublons).
- **Résultat** : des findings vérifiés, tous d'origine préexistant, et une section « non couvert ».
- **Pièges** : une campagne coûte cher ; acceptez de la découper en passes ; qualifiez ensuite chaque ticket **confirmé** ou **faux positif** (G6).

### 4.12 Auditer un dépôt

- **Objectif** : un diagnostic complet (architecture, qualité, tests, sécurité, dépendances, CI, documentation), scoré, avec un plan d'action.
- **Agent** : `repo-audit` ; `portfolio-audit` pour plusieurs dépôts et leurs coutures. Skill : `audit-method`.
- **Prompt type** :

  ```text
  Audite le dépôt d'Atlas. Commence par l'inventaire et le plan de couverture
  module × dimension ; annonce le nombre de délégations et attends mon go.
  ```

- **Ce que fait l'agent** : inventaire ; plan de couverture ; **attente de confirmation** ; délégations ; consolidation ; scores par catégorie **justifiés par des findings** ; plan d'action par stack de correction ; section « non couvert ».
- **Gates** : le plan avant lancement ; les tickets (brouillons d'abord).
- **Résultat** : un rapport dans `docs/audits/`.
- **Pièges** : un score sans justification factuelle est invalide ; lisez « non couvert » avant de conclure que tout va bien.

### 4.13 Modifier la CI

- **Objectif** : changer la définition du pipeline (job, règle, étape).
- **Agent** : `ci-change` (**peut modifier** ; commandes sur accord). Skill : `ci-pipeline`.
- **Prompt type** :

  ```text
  Modifie la CI : ajoute à l'étape de lint un job qui vérifie le format des messages
  de commit de la branche. Règles de déclenchement explicites, image épinglée.
  N'affaiblis aucun contrôle existant.
  ```

- **Ce que fait l'agent** : reformule le changement et son intention ; implémente ; valide localement ce qui peut l'être (syntaxe, cohérence des dépendances entre jobs, variables, images épinglées) ; **annonce les effets** (pipelines touchés, durée) ; prépare branche et commits après validation.
- **Gates** : reformulation ; annonce des effets ; branche et commits ; la PR reste humaine.
- **Résultat** : une modification locale, puis une branche prête.
- **Pièges** : tout contrôle affaibli est signalé **en gras** ; la CI ne se vérifie vraiment… qu'en CI (P14) ; sans connecteur vers la forge, l'agent travaille en local et liste les étapes manuelles (P15).

### 4.14 Modifier le déploiement

- **Objectif** : changer les manifests de déploiement ou la configuration GitOps.
- **Agent** : `ops-change` (**peut modifier** ; commandes sur accord ; **aucune commande sur un environnement**). Skills : `deployment-manifests`, `gitops`.
- **Prompt type** :

  ```text
  Modifie le déploiement : ajoute des réservations et limites CPU et mémoire au
  service facturation. Environnement le plus bas d'abord.
  Donne-moi le diff de rendu avant/après pour chaque environnement.
  ```

- **Ce que fait l'agent** : reformule (environnement, effet attendu) ; modifie ; **valide par le rendu** des manifests par environnement et produit le **diff de rendu** ; annonce les effets (ressources modifiées, champs immuables, comportement de synchronisation) ; prépare branche et commits après validation, diff de rendu dans la description.
- **Gates** : reformulation, diff de rendu, branche ; la promotion reste humaine (H9 du [06](06-cycle-de-vie-d-un-ticket-avec-l-ia.md)).
- **Pièges** : **jamais de commande vers l'orchestrateur de conteneurs** ni de synchronisation forcée (G3) : si l'agent en propose une, refusez ; les valeurs par environnement vivent souvent dans un dépôt de déploiement séparé.

### 4.15 Produire un diagramme

- **Objectif** : un diagramme lisible, au style commun.
- **Agent** : l'agent généraliste, avec le skill adapté :

  | Besoin | Skill |
  |---|---|
  | Flux, séquence, classes, états | `diagram-flow` |
  | Modèle de données | `diagram-data-model` |
  | Architecture (contexte → conteneurs → composants, C4) | `diagram-c4` |
  | Palette, formes, légende communes | `diagram-style` (appliqué par les autres) |

- **Prompt type** :

  ```text
  Applique le skill diagram-data-model. Modèle de données du module facturation à
  partir des fichiers de mapping de l'ORM (src/facturation/persistance).
  Un diagramme Mermaid, légende incluse. Écris-le dans docs/diagrams/facturation-donnees.md.
  Signale les relations que tu n'as pas pu établir avec certitude.
  ```

- **Résultat** : un fichier Markdown avec le diagramme (et un rendu image si votre outillage le permet).
- **Pièges** : un diagramme généré depuis le code peut omettre des relations configurées ailleurs ; comparez-le à une source connue. Voir [11 — Documentation produite avec l'IA](11-documentation-produite-avec-l-ia.md).

### 4.16 Convertir un document

- **Objectif** : transformer un document de traitement de texte ou un PDF en Markdown exploitable.
- **Agent** : l'agent généraliste avec le skill `doc-converter` (outils de conversion locaux). `spec-writer` l'utilise aussi pour un document métier.
- **Prompt type** :

  ```text
  Applique le skill doc-converter. Convertis <chemin du document> en Markdown dans
  docs/analysis/PROJ-140-analyse-metier.md. Garde les tableaux et la numérotation.
  Liste ce qui n'a pas pu être converti fidèlement.
  ```

- **Pièges** : relisez tableaux et listes numérotées ; un document confidentiel ne se dépose pas dans le dépôt sans accord ; préférez des outils de conversion **locaux** (voir [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)).

### 4.17 Suivre les métriques d'équipe

- **Objectif** : produire les tendances de l'équipe (délai de cycle, taille des PR, passes de revue, findings confirmés et faux positifs).
- **Agent** : l'agent généraliste avec le skill `team-metrics`.
- **Prompt type** :

  ```text
  Applique le skill team-metrics. Mets à jour le tableau de bord de l'équipe pour le
  mois écoulé à partir de l'historique git et des exports de la forge.
  Résume les tendances par rapport au mois précédent.
  ```

- **Ce que fait l'agent** : lance les scripts de collecte (en lecture seule sur les dépôts : pas de changement de branche, pas de réinitialisation), vérifie la sortie (erreurs, données périmées, cohérence), restitue les tendances.
- **Pièges** : **tendances d'équipe, jamais d'évaluation individuelle** ; un tableau généré ne s'édite pas à la main ; les données nominatives ne sortent pas de l'équipe. Voir [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md).

---

## 5. Répondre à l'agent

### 5.1 Quand l'agent pose une question

Tous les agents appliquent la même règle (P2, P3) : en cas de doute, ils **demandent avant d'agir**, avec des options, leurs avantages et inconvénients, et une recommandation. Ils ne décident seuls que l'évident, le réversible et le conforme.

Exemple de question :

```text
Question avant la tranche 2 : où placer la règle « un avoir ne peut pas dépasser
le restant dû » ?

A. Dans l'entité Facture (méthode d'émission d'avoir avec garde)
   + invariant protégé partout          − touche l'entité et ses tests
B. Dans le gestionnaire de la commande « émettre un avoir »
   + changement local                   − règle contournable par un autre point d'entrée
C. Dans le validateur d'entrée
   + message d'erreur homogène          − la règle métier sort du domaine

Recommandation : A, c'est un invariant du domaine ; B et C le laissent contournable.
```

**Comment bien répondre**

1. **Lisez toutes les options**, pas seulement la recommandation.
2. **Répondez par la lettre et une raison** : « A, d'accord avec l'argument d'invariant. » La raison guide les choix suivants.
3. **Ajoutez ce que l'agent ne pouvait pas savoir** : « A, sans renommer la méthode publique existante : elle est appelée par le module clients. »
4. **Si aucune option ne convient, dites-le** et donnez la direction : « Aucune : la règle existe déjà dans la politique de facturation, réutilise-la. »
5. **Si vous ne savez pas**, ne choisissez pas au hasard : « Je demande au PO ; mets la tranche 2 en attente et fais la tranche 3. »
6. **Évitez « OK », « vas-y », « comme tu veux »** sur une question à options.

### 5.2 Donner un mandat d'autonomie

Un **mandat d'autonomie** est une exception explicite à P2 : l'agent peut trancher seul **dans des limites que vous fixez**, en tenant un **journal** de chaque choix (choix · options écartées · raison).

- Utile quand les choix restants sont nombreux, de faible portée et réversibles : nommage interne, placement des tests, ordre des fichiers.
- Dangereux sur tout ce qui engage le métier, les contrats, les données ou la sécurité.
- Un bon mandat est **borné** en périmètre, en types de choix et en durée ; il **exclut explicitement** ce qui reste à vous ; il **exige le journal**, que vous **lisez** à la fin.
- Il ne lève jamais P1 (gestes irréversibles) ni P7 (test d'abord).

Formulation prête à copier : [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md), section « Mandat d'autonomie borné ».

### 5.3 Valider un plan

Un plan (triage, tranches, correction d'un fil) se valide **avant** le code :

- [ ] Le problème reformulé est le bon.
- [ ] Le plan est mono-sujet.
- [ ] Chaque critère d'acceptation (ou chaque point de la demande du relecteur) a une étape et un test.
- [ ] Pour un bug, le test rouge de reproduction est décrit.
- [ ] Les fichiers touchés sont plausibles ; j'en ai ouvert au moins un.
- [ ] Les frontières sont respectées (modules partagés, sens des dépendances entre couches).
- [ ] Les risques sont listés (migration, contrat, message asynchrone, identité, déploiement).
- [ ] Les questions ouvertes ont une réponse ou un report explicite.
- [ ] Les extensions de périmètre sont signalées et justifiées, ou retirées.

Réponse explicite : « Plan validé tel quel » ou « Plan validé avec ces modifications : … ».

### 5.4 Refuser ou recadrer

| Situation | Que faire |
|---|---|
| L'agent part dans une mauvaise direction pendant qu'il travaille | Interrompre, puis expliquer ; ou envoyer un message de réorientation |
| Le résultat du dernier tour est à jeter | Annuler le tour, corriger votre message, renvoyer |
| Le plan ne convient pas | « Plan refusé : <raison>. Refais-le avec <contrainte>. » |
| L'agent veut élargir le périmètre | « Hors périmètre. Note-le dans le résumé pour un autre ticket. » |
| L'agent demande une commande inattendue | Refuser ; demander pourquoi |
| La session est confuse après plusieurs corrections | Nouvelle session avec un message de départ propre qui reprend les décisions |
| L'agent affirme sans preuve | « Montre la commande lancée et sa sortie » ou « cite le fichier et la ligne » |

---

## 6. Bonnes pratiques

### 6.1 Un sujet par session et par branche

- Une **branche** porte un seul sujet : `type/PROJ-n-description-courte`.
- Une **session** traite une seule tâche ; une nouvelle à chaque étape du cycle.
- Un correctif et une fonctionnalité font deux PR.

### 6.2 Donner le contexte, jamais la conclusion attendue

Donnez à l'agent ce qu'il ne peut pas deviner : le ticket et le rapport de triage validé ; les fichiers concernés ; la base et le périmètre de livraison ; les contraintes (ce qu'on ne touche pas, ce qui est décidé).

Mais **à un relecteur** (`review-coordinator`, `bug-hunter`, `repo-audit`), **ne donnez jamais la conclusion attendue**. « Regarde surtout X, je pense qu'il y a un problème de Y » ne cadre pas la revue, il la dicte : elle **confirme au lieu de découvrir**. Un soupçon se transmet comme un **périmètre** (« inclure ce fichier »), pas comme une **hypothèse**.

### 6.3 Vérifier ce que l'IA affirme

- Une preuve = **commande · résultat brut · verdict** (P11). Un « OK » vérifiable par un outil mais sans commande citée vaut « non concluant ».
- Ouvrez le `fichier:ligne` cité pour les points importants.
- Une **hypothèse** reste une hypothèse tant qu'un test ne l'a pas confirmée.
- Les versions de bibliothèques et de langages se vérifient dans leur documentation, pas dans la « mémoire » du modèle.
- Allez voir les sessions des sous-agents quand un résumé vous surprend.

### 6.4 Relire tout diff

Avant chaque commit, relisez le diff non commité. Cherchez : fichiers inattendus, suppressions, changements de comportement non demandés, secrets ou données personnelles, fichiers générés modifiés à la main.

### 6.5 Garder la main sur commit et push

- Les coordinateurs (`feature-implement`, `bug-fix`, `self-review`) ne commitent pas et n'ouvrent pas de PR. `review-fix`, `ci-change` et `ops-change` peuvent préparer un commit **après votre validation explicite**.
- Configurez votre harnais pour **demander** avant `git commit` et `git push`, ou pour les interdire aux agents (voir [15 — Mise en place technique](15-mise-en-place-technique.md)).
- Un hook local de formatage aide ; **la CI reste la source de vérité** (P14).

### 6.6 Gérer la taille du contexte

- Sessions courtes ; une par étape.
- Joignez ce qui sert, pas tout un dossier.
- Laissez les coordinateurs déléguer la lecture à des sous-agents.
- Compactez entre deux étapes, pas au milieu d'une tranche.
- Quand un agent signale que son contexte se charge, acceptez de découper.

### 6.7 Respecter la doctrine du dépôt

- Vérifiez que le **fichier d'instructions du dépôt** (G2) indique où se trouvent ADR, specs et conventions : c'est ce qui évite les faux positifs en revue.
- Ne modifiez pas une copie locale des agents ou skills : proposez le changement par PR dans le dépôt de doctrine (G1). Voir [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md).

---

## 7. Lire les sorties

### 7.1 Le rapport de triage

| Lire en premier | Pourquoi |
|---|---|
| Reformulation (attendu / constaté, périmètre) | Si elle est fausse, tout le reste l'est |
| Causes candidates et niveau de confiance | Une cause « hypothèse » n'a pas de code à l'appui |
| Questions au rapporteur | Si la liste est longue, le ticket n'est pas prêt |
| Plan : étapes, tests, risques | C'est ce que vous validez |
| Fichiers localisés | Ouvrez-en un pour vérifier |

### 7.2 Le plan de tranches

En deux minutes : l'**ordre** des tranches ; un **test rouge** décrit par tranche ; chaque **critère d'acceptation** rattaché à une tranche ; les **questions** ouvertes ; la **dette** et les risques annoncés. Gabarit : [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md).

### 7.3 Le rapport d'une tranche

Compact par construction : fichiers touchés, tests ajoutés et passants, **écarts au plan**. Lisez d'abord la ligne « écarts » : un écart non expliqué est une question à poser. Le résumé final du coordinateur ajoute la traçabilité critère → test, les décisions prises et la proposition de commits.

### 7.4 Le résumé de self-review

| Bloc | Ce que vous en faites |
|---|---|
| En-tête : état relu, fichiers non commités | Vérifier que c'est bien votre diff |
| Corrigé | Relire le diff de ces corrections |
| À votre décision | Trancher |
| Dette relevée (préexistant) | Créer un ticket, ne pas corriger dans cette branche |
| Relève de la revue formelle | Mentionner dans la PR ; un 🔴 bloquant de sécurité se traite tout de suite |
| Matrice de couverture | Repérer ce qui **n'a pas** été vérifié (« non concluant », « N/A » motivé) |

### 7.5 Le rapport de revue formelle

Ordre de lecture recommandé :

1. **En-tête** : le **SHA revu**. Un rapport sans SHA n'est pas rejouable.
2. **Verdict** : deux ou trois lignes (mergeable ou non, ce qui bloque), puis le tableau des compteurs par sévérité et section.
3. **Index des findings** : `id · sévérité · titre · fichier:ligne · origine · stack de correction`.
4. **Trois sections**, chacune triée par sévérité : **dans le périmètre** (se corrige dans la PR) · **hors périmètre** (préexistant ou externe → tickets de dette) · **transverse** (socle partagé, contrats entre stacks).
5. **Blocs de findings** auto-portants : fait, scénario, extrait minimal, contrat de mise en œuvre dès 🟠 majeur.
6. **Matrice de couverture consolidée** : ce qui a été vérifié et ce qui ne l'a pas été.
7. **Qui a relu quoi**, sous quel angle.

| Élément | Valeurs |
|---|---|
| Sévérité | 🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion — la pastille double le mot, ne le remplace pas |
| Identifiant | `DIM-n` : `BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT` ; préfixe de passe en multi-passes (`P2-SEC-1`) |
| Origine | périmètre · préexistant · externe |
| Stack de correction | front · back · plateforme · transverse |
| Verdict de matrice | OK (avec la preuve) · finding · N/A (avec la raison) · non concluant |

**Décision de merge** : seul un 🔴 bloquant d'origine périmètre bloque, sauf un 🔴 bloquant de sécurité, qui bloque même s'il est préexistant. Gabarit : [modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md).

---

## 8. Erreurs fréquentes

| Erreur | Conséquence | Comment l'éviter |
|---|---|---|
| Lancer l'implémentation sans plan validé | Plan approximatif, questions en cascade | Triage d'abord, plan validé |
| Répondre « OK » à une question à options | L'agent applique sa recommandation sans vos contraintes | Lettre, raison, contraintes (5.1) |
| Mandat d'autonomie illimité | Choix structurants faits sans vous | Mandat borné, exclusions, journal lu |
| Conclusion attendue dans une demande de revue | Revue qui confirme au lieu de découvrir | Périmètre, pas hypothèse (6.2) |
| Revue demandée avant d'avoir poussé | Revue sur un état invisible ou périmé | Pousser, puis demander ; vérifier le SHA |
| Correctif et fonctionnalité dans la même branche | PR difficile à relire et à annuler | Une session, une branche, un sujet |
| Autorisation permanente sur une commande à effet | Commandes futures exécutées sans vous | Autoriser une fois ; permanent seulement en lecture |
| Croire que l'annulation du harnais défait tout | Commits, base de données, processus restent | git comme filet ; relire `git diff` |
| Session gardée des heures | Compaction et perte de consignes | Nouvelle session par tâche |
| Committer sans relire le diff | Fichiers inattendus, comportement non demandé | Relecture fichier par fichier |
| Corriger les occurrences sœurs ou la dette dans la même branche | Périmètre qui gonfle | Ticket séparé |
| Prendre une hypothèse pour un fait | Correction à côté | Test rouge de reproduction d'abord |
| Laisser un agent agir sur un environnement | Effet direct non tracé | Refuser ; tout passe par PR et outil GitOps (G3) |
| Éditer à la main un fichier généré | Écrasé à la prochaine génération ; dérive détectée en CI | Modifier la source et régénérer |
| Répondre à un fil avec un texte non validé | Le relecteur lit un texte que l'auteur n'a pas validé | Reprendre mot pour mot le résumé validé |
| Commit de correction sans `Corrige: <id>` | Finding impossible à rapprocher de son commit | Un footer par finding fermé |
| Présenter les métriques comme une évaluation individuelle | Perte de confiance, risque juridique | Tendances d'équipe uniquement |

---

## 9. Checklists imprimables

### 9.1 Avant de lancer un agent

- [ ] Je suis sur la **bonne branche**, à jour de la branche cible.
- [ ] La session est ouverte **à la racine** du dépôt ou du worktree.
- [ ] J'ai choisi **l'agent adapté** (tableau de la section 4).
- [ ] C'est une **nouvelle session** pour cette tâche.
- [ ] Mon message contient : objectif, ticket, périmètre, base, contraintes, sortie attendue, critère de fin.
- [ ] Aucune **conclusion attendue** si c'est une revue.
- [ ] Mon travail en cours est **commité ou mis de côté** si l'agent peut modifier des fichiers.

### 9.2 Avant de valider un plan

- [ ] La reformulation est exacte.
- [ ] Le plan est mono-sujet.
- [ ] Chaque critère ou demande a une étape et un test.
- [ ] Pour un bug : le test rouge de reproduction est décrit.
- [ ] Les fichiers cités sont plausibles (j'en ai ouvert un).
- [ ] Les risques sont listés.
- [ ] Les questions ouvertes ont une réponse ou un report explicite.
- [ ] Ma réponse est explicite : « validé tel quel » ou « validé avec : … ».

### 9.3 Avant de committer

- [ ] J'ai relu **tout** le diff.
- [ ] Aucun fichier inattendu, aucun secret, aucune donnée personnelle.
- [ ] Les tests du périmètre passent — commande lancée, sortie lue.
- [ ] Le build passe.
- [ ] `self-review` est passé ; les points « à décider » sont tranchés.
- [ ] Message au format Conventional Commits, avec `Refs: PROJ-n`.
- [ ] Un commit = un changement logique ; refactor et changement de comportement séparés.

### 9.4 Avant d'ouvrir la PR

- [ ] La branche porte un seul sujet et suit `type/PROJ-n-description`.
- [ ] La branche est poussée.
- [ ] La description suit le gabarit : Contexte · Changements · Ticket lié · Tests effectués · Risques et retour arrière · Checklist.
- [ ] « Tests effectués » contient des commandes et des résultats.
- [ ] La dette relevée est notée (ticket ou mention).

### 9.5 Avant de répondre à un fil de revue

- [ ] J'ai lu la demande littérale et les réponses déjà postées.
- [ ] Je traite les lots dans l'ordre publié ; je ne rouvre pas une option écartée.
- [ ] Un désaccord avec le contrat est dit dans le fil **avant** de coder.
- [ ] Le plan de correction, puis le résumé, ont été validés.
- [ ] Build, tests et lint sont verts **après la dernière modification**.
- [ ] Chaque commit porte un `Corrige: <id>` par finding fermé.
- [ ] La réponse dit : fait (commits cités) · écarté (raison) · question.

---

## 10. Adapter à votre contexte

| Point de variation | Décision à prendre | Options | Recommandation |
|---|---|---|---|
| Harnais d'agents | Lequel, et comment l'équipe apprend ses gestes | Un harnais commun · liberté individuelle | Un harnais commun par équipe, avec une **fiche interne d'une page** traduisant chaque geste de la section 3 ; voir [23 — Choisir son outillage](23-choisir-son-outillage.md) |
| Autorisations par défaut | Ce que les agents peuvent faire sans demander | Tout demander · lecture libre, effets demandés · tout autoriser | Lecture libre, **tout effet demandé**, `git push` et commandes vers un environnement interdits (G4) |
| Sélection des agents | Qui voit quels agents | Tous pour tous · par rôle | Tous visibles, mais `ci-change` et `ops-change` réservés aux responsables plateforme si votre harnais le permet |
| Connecteurs (MCP) | Lesquels activer | Aucun · lecture seule · lecture et écriture | Commencer par la **lecture seule** sur l'outil de ticketing et la forge ; écriture seulement pour publier des brouillons validés ([13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md)) |
| Petite équipe | Qui valide les plans et les lots | Auteur seul · binôme · rotation | Plan validé par l'auteur ; lots et merge par une autre personne |
| Débutants | Quel niveau d'autonomie | Mêmes règles · gates renforcés | Pas de mandat d'autonomie les premières semaines ; binôme pour la première revue ([18 — Onboarding](18-onboarding.md)) |
| Données sensibles | Ce qui peut être joint à un agent | Tout · code seulement · rien hors outils locaux | Politique écrite dans la charte d'usage ([modeles/modele-charte-usage-ia.md](modeles/modele-charte-usage-ia.md)) |
| Pas de forge avec fils de discussion | Où traiter les lots | Commentaires · fichier versionné | Un fichier `docs/reviews/…` par revue, un titre par lot |

---

## 11. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) — les principes P1 à P15 et G1 à G6
- [02 — Lexique](02-lexique.md) — agent, skill, worktree, posture, finding, lot
- [04 — Catalogue des agents](04-catalogue-des-agents.md) et [05 — Catalogue des skills](05-catalogue-des-skills.md)
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — le parcours complet
- [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md) — prompts prêts à copier
- [09 — Revue de code assistée](09-revue-de-code-assistee.md)
- [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md)
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [16 — FAQ et dépannage](16-faq-et-depannage.md)
- [19 — Guide par rôle](19-guide-par-role.md)
- [modeles/README.md](modeles/README.md) — gabarits prêts à copier

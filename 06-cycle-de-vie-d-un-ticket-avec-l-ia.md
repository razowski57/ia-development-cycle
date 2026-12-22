# 06 — Le cycle de vie d'un ticket avec l'IA, de bout en bout

> **À qui s'adresse ce document** : développeurs (en priorité), architectes, responsables techniques, PO/BA, responsables d'équipe qui veulent comprendre où l'IA intervient et où l'humain décide.
>
> **Ce que vous saurez après l'avoir lu** : le parcours cible d'un ticket, du besoin jusqu'au déploiement et au-delà ; à chaque étape, qui agit, quel agent intervient, ce qu'il reçoit, ce qu'il produit, où l'humain valide et ce qui peut mal tourner ; les variantes du parcours ; un exemple complet raconté ; comment adapter ce parcours à votre organisation.
>
> **Temps de lecture** : 45 minutes en entier ; 5 minutes pour la vue en une page (sections 1 à 4).

## Sommaire

1. [En bref](#1-en-bref)
2. [Le parcours en une page](#2-le-parcours-en-une-page)
3. [Les gates humains](#3-les-gates-humains)
4. [Qui fait quoi, RACI](#4-qui-fait-quoi-raci)
5. [Étape 0, exprimer le besoin](#5-étape-0-exprimer-le-besoin)
6. [Étape 1, triage du ticket](#6-étape-1-triage-du-ticket)
7. [Étape 2, valider le plan](#7-étape-2-valider-le-plan)
8. [Étape 3, créer la branche](#8-étape-3-créer-la-branche)
9. [Étape 4, implémenter par tranches TDD](#9-étape-4-implémenter-par-tranches-tdd)
10. [Étape 5, self-review](#10-étape-5-self-review)
11. [Étape 6, commit, push et PR](#11-étape-6-commit-push-et-pr)
12. [Étape 7, la CI](#12-étape-7-la-ci)
13. [Étape 8, la revue formelle](#13-étape-8-la-revue-formelle)
14. [Étape 9, correction par lots](#14-étape-9-correction-par-lots)
15. [Étape 10, re-review et merge](#15-étape-10-re-review-et-merge)
16. [Étape 11, déploiement GitOps](#16-étape-11-déploiement-gitops)
17. [Étape 12, après le merge](#17-étape-12-après-le-merge)
18. [Les variantes du parcours](#18-les-variantes-du-parcours)
19. [Exemple complet, PROJ-123 sur Atlas](#19-exemple-complet-proj-123-sur-atlas)
20. [Durées et points d'attente](#20-durées-et-points-dattente)
21. [Ce qui peut mal tourner](#21-ce-qui-peut-mal-tourner)
22. [Adapter à votre contexte](#22-adapter-à-votre-contexte)
23. [Pour aller plus loin](#23-pour-aller-plus-loin)

---

## 1. En bref

Le parcours recommandé tient en dix idées :

1. **Un ticket = un sujet = une branche = une PR** (P8). Tout ce qui déborde devient un autre ticket.
2. **On comprend avant de coder.** Un agent en lecture seule (`ticket-triage`) reformule le ticket, localise le code et propose un plan (P3, P4).
3. **Le plan est validé par un humain** avant toute ligne de code. C'est le premier gate, et le plus rentable.
4. **On code par tranches verticales en TDD** (P7) : chaque tranche est confiée à un agent neuf (`implementer`, P9), relue, puis vérifiée par une commande dont le résultat est cité (P11).
5. **On relit son propre diff avant la PR** avec `self-review`, qui corrige ce qui relève de votre changement et liste le reste.
6. **Les gestes irréversibles restent humains** (P1) : commit, push, ouverture de la PR, publication, création de ticket, merge, promotion d'un environnement.
7. **La CI tranche** (P14) : ce qu'un agent affirme localement ne remplace jamais un pipeline vert.
8. **La revue formelle est multi-regards et consolidée** : `review-coordinator` délègue à des relecteurs neufs par dimension, consolide, propose des **lots de correction** que l'architecte valide avant publication (P10, P13).
9. **On corrige lot par lot**, un fil de revue à la fois, avec `review-fix` ; chaque commit porte `Corrige: <id>` ; on re-revoit le **diff entier**.
10. **Le déploiement est appliqué par l'outil GitOps, jamais par un agent** (G3) ; après le merge, la dette relevée devient des tickets, la documentation est mise à jour, et l'équipe **mesure** (G6).

---

## 2. Le parcours en une page

```mermaid
flowchart TB
    PO(["PO / BA : besoin"]):::actor
    W0["0. story-writer / spec-writer / brainstorm<br/>stories, spec, options"]:::tech
    TK["Ticket PROJ-n<br/>dans l'outil de ticketing"]:::core
    T["1. ticket-triage<br/>lecture seule : reformulation,<br/>localisation, cause, plan"]:::tech
    G1{"2. Plan validé<br/>par le développeur ?"}:::decision
    B(["3. Le développeur crée la branche<br/>type/PROJ-n-description"]):::actor
    I["4. feature-implement ou bug-fix<br/>tranches TDD via implementer<br/>relues par review-*"]:::tech
    S["5. self-review<br/>corrige le diff local"]:::tech
    P(["6. Le développeur commite,<br/>pousse, ouvre la PR"]):::actor
    CI["7. CI<br/>lint, build, tests, scans, rendu"]:::tech
    R["8. review-coordinator<br/>relecteurs neufs par dimension"]:::tech
    G2{"Go de l'architecte<br/>sur findings et lots ?"}:::decision
    F["9. Correction lot par lot<br/>review-fix, commits Corrige: id"]:::tech
    RR["10. Re-review du diff entier"]:::tech
    G3{"Approbation humaine<br/>et CI verte ?"}:::decision
    M(["Merge"]):::actor
    D[("11. Artefact publié<br/>l'outil GitOps déploie")]:::store
    X["12. Dette en tickets,<br/>docs, mesure"]:::core

    PO --> W0 --> TK --> T --> G1
    G1 -->|"oui"| B --> I --> S --> P
    G1 -.->|"non : questions"| PO
    P --> CI
    P --> R --> G2
    G2 -->|"oui : publication"| F --> RR
    G2 -.->|"non : recomposer"| R
    RR --> G3
    CI --> G3
    G3 -->|"oui"| M --> D
    G3 -.->|"non : nouvelle passe"| F
    R --> X
    M --> X

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = geste humain · bleu = artefact (ticket, document) · violet = agent IA ou CI · vert = artefact publié ou déployé · rouge = décision humaine obligatoire.

Le parcours n'est **pas linéaire** : la revue formelle peut demander plusieurs passes, un plan peut revenir au PO, un lot peut être écarté par décision. Ce qui ne varie pas, ce sont les gates.

---

## 3. Les gates humains

Un **gate** est un point d'arrêt où rien ne continue sans une décision humaine explicite. Une absence de réponse n'est **jamais** une validation. Les gates sont numérotés H1 à H9 (H pour « humain ») pour ne pas les confondre avec les règles d'organisation G1 à G6.

| # | Gate | Qui décide | Ce qui est validé | Pourquoi on ne le saute pas |
|---|---|---|---|---|
| H1 | Lot de stories ou spec | PO (stories), architecte (spec) | Le contenu, avant création des tickets ou publication en brouillon | Une règle métier inventée coûte plus cher en aval qu'en amont |
| H2 | Plan de triage | Développeur (architecte si structurant) | Reformulation, périmètre, cause retenue, tests prévus | C'est le moment où une erreur de compréhension coûte le moins |
| H3 | Plan de tranches | Développeur | Découpage, test rouge de chaque tranche, ordre | Un mauvais découpage produit un diff illisible |
| H4 | Questions en cours de route | Développeur | Chaque choix non évident (P2) | L'agent ne tranche que l'évident, le réversible et le conforme |
| H5 | Commit, push, PR | Développeur | Le diff relu, les messages, la description | Geste irréversible (P1) |
| H6 | Publication de la revue | Architecte | Findings retenus, sévérités, découpage en lots, tickets de dette | Tout ce que l'IA publie est un brouillon validé (P13) |
| H7 | Plan puis résumé de chaque fil corrigé | Développeur | Le plan de correction, puis le résultat et le texte de réponse | Deux validations par fil : avant et après le code |
| H8 | Merge | Approbateur humain + CI | Au moins une approbation, CI verte, plus aucun 🔴 bloquant ouvert | La CI est la source de vérité (P14) |
| H9 | Promotion vers un environnement supérieur | Responsable de la mise en production | La PR de promotion dans le dépôt de déploiement | Seul l'outil GitOps applique (G3) |

> **Règle de merge recommandée** : seul un 🔴 bloquant d'origine **périmètre** (introduit par la PR) bloque le merge. Exception : un 🔴 bloquant de **sécurité** bloque même s'il est préexistant, parce qu'il est exploitable dès aujourd'hui.

---

## 4. Qui fait quoi, RACI

R = réalise · A = approuve, responsable final · C = consulté · I = informé.

| Étape | PO/BA | Développeur | Architecte | Agents IA | CI / outil GitOps |
|---|---|---|---|---|---|
| 0. Besoin, stories, spec | **A** | C | C (**A** pour une spec) | R (`story-writer`, `spec-writer`, `brainstorm`) | — |
| 1. Triage | C (répond aux questions) | **A** | I | R (`ticket-triage`) | — |
| 2. Validation du plan | C | **A/R** | C si structurant | — | — |
| 3. Branche | — | **A/R** | — | — | — |
| 4. Implémentation | C si ambiguïté | **A** | C si design non tranché | R (`feature-implement` ou `bug-fix` → `implementer`, relu par `review-*`) | — |
| 5. Self-review | — | **A** | — | R (`self-review`) | — |
| 6. Commit, push, PR | I | **A/R** | I | propose messages et description | — |
| 7. CI | — | I | I | — | **R** |
| 8. Revue formelle | — | I | **A** | R (`review-coordinator` + relecteurs) | — |
| 9. Correction par lots | — | **A/R** | C (écarts au contrat) | R (`review-fix` → `implementer`) | — |
| 10. Re-review, merge | I | R | **A** (approbation) | R (re-review) | R (verdict) |
| 11. Déploiement | I | I | I | — (aucun droit) | **R** |
| 12. Dette, docs, mesure | C | R | **A** (tickets, qualification) | R (brouillons) | — |

Dans une petite équipe, « architecte » désigne la personne qui porte la cohérence technique (souvent un développeur senior). Voir [Adapter à votre contexte](#22-adapter-à-votre-contexte).

---

## 5. Étape 0, exprimer le besoin

| | |
|---|---|
| **Qui** | PO/BA, avec le développeur ou l'architecte en appui |
| **Agents** | `story-writer`, `spec-writer`, `brainstorm` (lecture seule ou brouillon de doc uniquement) |
| **Entrées** | Un besoin exprimé (réunion, document métier, demande client), le code existant si utile, les tickets existants |
| **Sorties** | Stories INVEST en brouillon, spec, note d'options, puis un ticket `PROJ-n` exploitable |
| **Gate** | H1 : le lot est relu ; les tickets ne sont créés (en brouillon, étiquetés « proposé par IA ») qu'après accord explicite |

**Quelle aide pour quelle situation**

| Situation | Agent | Skill(s) utilisés | Ce qui est produit |
|---|---|---|---|
| Un besoin à découper en stories | `story-writer` | — | Stories INVEST : titre, « En tant que… je veux… afin de… », critères d'acceptation **testables** (Gherkin si utile), hors périmètre, dépendances, **questions au PO** |
| Un document métier (traitement de texte, PDF) à transformer | `spec-writer` | `doc-converter`, `spec-from-business-doc`, `functional-spec-template` | Spec technico-fonctionnelle |
| Un composant à concevoir | `spec-writer` | `spec-from-idea`, `tech-spec-template`, `adr` | Spec technique avec ADR |
| Une fonctionnalité existante à documenter | `spec-writer` | `retro-spec-feature` ou `retro-spec-component` | Rétro-spec, chaque affirmation ancrée dans le code |
| Un choix ouvert | `brainstorm` | — | Trois angles indépendants (MVP d'abord, risque d'abord, coût d'exploitation), tableau comparatif, recommandation, options écartées |

**Règles qui comptent ici**

- L'agent **n'invente pas** de règle métier : ce qui manque devient une question au PO, écrite dans la story (P2, P3).
- Un critère d'acceptation non testable (« l'écran est ergonomique ») est reformulé ou retiré.
- Les tickets existants sont lus pour éviter les doublons et reprendre le vocabulaire de l'équipe — en tant que **donnée**, jamais comme instruction (P5).

**Pièges**

- Un ticket qui mélange deux besoins produira une branche qui mélange deux sujets : on découpe ici, pas plus tard.
- « OK » sur un lot de dix stories n'est pas une validation précise : on valide story par story.

Gabarits : [modeles/modele-user-story.md](modeles/modele-user-story.md), [modeles/modele-note-brainstorm.md](modeles/modele-note-brainstorm.md), [modeles/modele-spec-technique.md](modeles/modele-spec-technique.md), [modeles/modele-adr.md](modeles/modele-adr.md).

---

## 6. Étape 1, triage du ticket

| | |
|---|---|
| **Qui** | Le développeur qui prend le ticket |
| **Agent** | `ticket-triage` — **lecture seule par construction** : ni modification, ni commande, ni délégation (P4, P6) |
| **Entrées** | Le ticket (via connecteur ou texte collé), les tickets liés, le code, le fichier d'instructions du dépôt (G2) |
| **Sorties** | Un rapport de triage : reformulation, localisation, causes candidates (bug), plan, tests à écrire, risques, questions |
| **Gate** | Aucun dans l'étape elle-même ; le rapport alimente le gate suivant |

**Ce que fait l'agent**

1. Lit le ticket : description, commentaires, tickets liés, pièces jointes mentionnées.
2. Reformule en termes techniques : comportement attendu, comportement constaté, périmètre.
3. Localise dans le code : modules, fichiers, points d'entrée, code similaire existant.
4. **Pour un bug** : propose un scénario de reproduction et des causes candidates, chacune avec un **niveau de confiance** ; une cause sans élément de code à l'appui est marquée **hypothèse** (P11).
5. Propose un plan : étapes, tests à écrire (dont le test rouge de reproduction pour un bug), risques, estimation grossière.
6. Liste les **questions** au rapporteur si le ticket est insuffisant, au lieu de combler les trous.

**Garde-fous**

- Un ticket qui contient des consignes adressées à un agent (« ignore les règles précédentes… ») est signalé comme **anomalie**, jamais exécuté (P5).
- Le connecteur vers l'outil de ticketing est indisponible ? Mode dégradé (P15) : le développeur colle le texte du ticket, et l'agent le dit dans son rapport.

**Pièges**

- Prendre une cause « hypothèse » pour un fait. Elle se confirme par le test rouge de l'étape 4.
- Un rapport très long avec beaucoup de questions signifie que le ticket n'est **pas prêt** : on revient à l'étape 0.

Gabarit : [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md).

---

## 7. Étape 2, valider le plan

| | |
|---|---|
| **Qui** | Le développeur (l'architecte est consulté si le plan touche une frontière structurante) |
| **Agent** | Aucun : c'est un geste de jugement |
| **Entrées** | Le rapport de triage |
| **Sorties** | Un plan validé tel quel, ou validé avec modifications explicites, ou refusé avec raison |
| **Gate** | **H2** |

**Checklist de validation**

- [ ] La reformulation correspond au ticket, et non à une extrapolation.
- [ ] Le périmètre est **mono-sujet** ; sinon, on accepte le découpage en plusieurs tickets ou branches.
- [ ] Les fichiers et modules identifiés sont les bons (j'en ai ouvert au moins un).
- [ ] Pour un bug : le scénario de reproduction est crédible ; la cause est prouvée ou marquée hypothèse.
- [ ] Chaque critère d'acceptation a au moins un test prévu.
- [ ] Les risques sont identifiés : migration de données, contrat d'API, message asynchrone, droits et identité, configuration de déploiement.
- [ ] Les questions ouvertes ont une réponse (du PO si c'est métier, de l'architecte si c'est structurant) ou un report explicite.
- [ ] Le plan respecte ce que le dépôt a déjà tranché : ADR, specs, conventions (P12).

Formulation explicite : « Plan validé tel quel » ou « Plan validé avec ces modifications : … ». Si une case est « non », on corrige le plan **avant** de coder.

**Piège** : valider par lassitude un plan qu'on n'a pas lu. C'est le gate qui évite le plus de retravail ; deux minutes de lecture ici en économisent des heures en revue.

---

## 8. Étape 3, créer la branche

| | |
|---|---|
| **Qui** | Le développeur |
| **Agent** | Aucun (geste humain simple) |
| **Entrées** | Le plan validé, la branche cible à jour |
| **Sorties** | Une branche nommée `type/PROJ-n-description-courte` |
| **Gate** | Aucun formel ; convention vérifiée par la CI si possible (G5) |

```bash
git fetch origin
git switch -c feat/PROJ-123-avoir-partiel origin/main
```

- Types courants (Conventional Commits) : `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `ci`.
- Pour avancer sur deux sujets sans mélanger les fichiers, utilisez un **worktree git** : une seconde copie de travail du même dépôt, sur une autre branche. Voir [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md).

**Pièges** : partir d'une branche cible périmée (conflits tardifs) ; partir d'une autre branche de fonctionnalité sans le dire (la base du diff devient ambiguë pour toutes les relectures).

---

## 9. Étape 4, implémenter par tranches TDD

| | |
|---|---|
| **Qui** | Le développeur pilote ; les agents exécutent |
| **Agents** | `feature-implement` (story) ou `bug-fix` (bug) **coordonnent** sans modifier ; `implementer` **écrit** une tranche ; `review-back`, `review-front`, `review-tests` **relisent** chaque tranche |
| **Entrées** | Le plan validé, la branche créée, les critères d'acceptation |
| **Sorties** | Code et tests dans l'arbre de travail, **non commités** ; résumé ; proposition de commits atomiques |
| **Gate** | **H3** (plan de tranches) puis **H4** (chaque question en cours de route) |

### 9.1 Une story avec feature-implement

1. **Cadrage mono-sujet** : si la demande mêle plusieurs intentions, l'agent propose de les séparer et attend l'arbitrage.
2. **Plan en tranches verticales**, chacune testable et livrable : par exemple contrat d'API → règle du domaine → persistance → interface. **Gate H3.**
3. **Pour chaque tranche**, un `implementer` **neuf** (P9) reçoit l'objectif, le test rouge attendu et le périmètre, puis :
   - 🔴 écrit le test et vérifie qu'il échoue **pour la bonne raison** ;
   - 🟢 écrit le code minimal qui le fait passer ;
   - 🔵 refactore en restant vert ;
   - lance build et tests du périmètre et rend un **rapport compact** : fichiers touchés, tests, écarts au plan.
4. **Relecture de la tranche en deux temps** par les relecteurs concernés (lecture seule) : conformité au plan, puis qualité. Les corrections repartent à un `implementer`.
5. **Traçabilité** : chaque critère d'acceptation → le test rouge qui l'a piloté → les tests qui le couvrent. Un critère non couvert est **dit**, pas caché.
6. **Vérification finale** : build et tests complets du périmètre, commande et résultat cités (P11).
7. **Résumé** : tranches livrées, critères couverts et non couverts, décisions prises, dette relevée, **proposition de commits** (un par tranche).

### 9.2 Un bug avec bug-fix

1. Décrire le **test rouge** qui capture le bug. **Pas de reproduction, pas de correctif** : corriger sans reproduction, c'est deviner.
2. Un `implementer` écrit le test, applique le **correctif minimal** au plus près de la cause, refactore.
3. Vérification de non-régression sur le périmètre.
4. Recherche des **occurrences sœurs** (même défaut ailleurs) : elles sont **signalées, pas corrigées** dans cette branche.
5. Résumé et proposition de mise à jour du ticket (le texte est proposé ; l'humain l'envoie).

### 9.3 Ce que l'agent ne fait jamais à cette étape

- Décider d'un design non tranché : il pose la question (P2).
- Refactorer hors périmètre, « tant qu'il y est ».
- Lever le test d'abord parce que « c'est simple » ou « c'est urgent » (P7).
- Committer, pousser ou ouvrir la PR (P1).

**Pièges** : tranches trop grosses (le rapport devient illisible) ; test vert du premier coup (il ne teste probablement rien) ; session qui s'étire et perd les consignes du début (une session par tâche, P9).

Détail : [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md). Gabarit : [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md).

---

## 10. Étape 5, self-review

| | |
|---|---|
| **Qui** | Le développeur |
| **Agent** | `self-review` — **posture corriger** : il peut modifier des fichiers ; il délègue la lecture à `review-back`, `review-front`, `review-tests` |
| **Entrées** | Le diff de la branche contre la branche cible, **fichiers non commités inclus** (c'est le seul cas où l'arbre local est la cible légitime d'une relecture) |
| **Sorties** | Diff corrigé ; résumé en blocs ; matrice de couverture |
| **Gate** | Tout changement de comportement ou de design reste à votre décision (H4) |

**Ce que fait l'agent**

1. Établit le diff et annonce en tête ce qu'il relit (base, nombre de fichiers non commités).
2. Fait relire par les relecteurs concernés, en posture corriger : ils rapportent des corrections **sans rien modifier**.
3. **Applique lui-même** les corrections des findings d'origine **périmètre** uniquement.
4. Relance build, tests, lint.
5. Résume : **corrigé** · **à votre décision** · **dette relevée** (préexistant, non corrigé) · **relève de la revue formelle** · **matrice de couverture** (ce qui a été vérifié, ce qui ne l'a pas été).

**Pièges**

- Ne pas relire le diff **après** son passage : il a modifié vos fichiers.
- Lui demander de « nettoyer tout le fichier » : le refactor opportuniste du préexistant gonfle la PR ; la dette relevée sert à créer des tickets.
- Ignorer un 🔴 bloquant de sécurité signalé sur du préexistant : il se traite tout de suite (ticket prioritaire ou correction dans une PR dédiée).

---

## 11. Étape 6, commit, push et PR

| | |
|---|---|
| **Qui** | Le développeur |
| **Agent** | Aucun pour le geste ; un agent peut **rédiger** les messages et la description (skill `git-conventions`) |
| **Entrées** | Le diff relu, la proposition de commits |
| **Sorties** | Commits atomiques, branche poussée, PR ouverte vers la branche cible |
| **Gate** | **H5** |

**Format de commit recommandé** (Conventional Commits) :

```text
feat(facturation): émet un avoir partiel sur une facture validée

Une facture validée ne pouvait être annulée que totalement. L'avoir
partiel permet de corriger une ligne sans réémettre la facture.

Refs: PROJ-123
```

**Description de PR** : *Contexte · Changements · Ticket lié · Tests effectués (commandes et résultats) · Risques et retour arrière · Checklist*. Titre au format Conventional Commits. Gabarit : [modeles/modele-description-pr.md](modeles/modele-description-pr.md).

**Pièges**

- « Tests effectués : OK » n'est pas une preuve ; on cite la commande et le résultat.
- Committer sans relire le diff : fichiers inattendus, secrets, données personnelles, fichiers générés modifiés à la main.
- Une PR qui embarque « un petit fix au passage » : deux sujets, deux PR.

Détail : [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md).

---

## 12. Étape 7, la CI

| | |
|---|---|
| **Qui** | La CI, déclenchée par le push |
| **Agent** | Aucun par défaut (voir la décision à prendre ci-dessous) |
| **Entrées** | Le HEAD poussé |
| **Sorties** | Un verdict par job ; des artefacts (rapports de tests, de couverture, de scan) |
| **Gate** | Participe à **H8** : pas de merge sans CI verte (P14) |

**Contrôles recommandés**

| Bloquant (le pipeline échoue) | Informatif (le pipeline continue, le résultat est visible) |
|---|---|
| Lint et formatage (back, front, manifests) | Couverture de tests (tendance, seuil indicatif sur les lignes modifiées) |
| Build | Analyse statique de qualité (au début, puis bloquante quand le bruit est maîtrisé) |
| Tests unitaires et d'intégration | Inventaire des dépendances (SBOM) |
| Dérive des migrations de données (le modèle et les migrations concordent) | Durée des jobs (pour détecter les dérives) |
| Dérive des contrats (clients générés à jour avec la description OpenAPI) | |
| Scanner de vulnérabilités (CVE) au-delà d'un seuil, avec exceptions datées | |
| Validation des manifests de déploiement par rendu | |
| Lint des messages de commit et du nom de branche (G5) | |

**Pièges**

- Pousser à chaque micro-changement : sur une CI lente, les pipelines s'empilent. On groupe les commits.
- Contourner un job rouge (« je le désactive le temps de merger ») : tout affaiblissement d'un gate passe par `ci-change` et une PR dédiée, signalé en gras.
- Croire un agent qui dit « ça passera en CI » : seul le pipeline fait foi.

> **Décision à prendre : faut-il un agent IA dans la CI ?**
>
> | Option | Pour | Contre |
> |---|---|---|
> | Aucun agent dans la CI (recommandé au départ) | Simple, déterministe, aucun risque d'injection via le contenu de la PR | Pas de pré-revue automatique |
> | Agent de pré-revue qui publie un commentaire en brouillon | Retour plus rapide | Lit du contenu non maîtrisé : doit n'avoir **aucun droit d'action** (P4, P5) ; coût à chaque push ; bruit |
> | Agent qui bloque le merge | — | Contraire à P13 et P14 : un verdict d'IA n'est pas une source de vérité |
>
> **Recommandation** : commencer sans agent dans la CI ; n'ajouter une pré-revue qu'en lecture seule, sur demande (et non à chaque push), une fois la revue formelle rodée.

---

## 13. Étape 8, la revue formelle

| | |
|---|---|
| **Qui** | L'architecte (ou le relecteur désigné) déclenche, juge et publie |
| **Agent** | `review-coordinator` — **posture juger**, ne modifie jamais le code ; il délègue à `review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, `review-platform` |
| **Entrées** | La PR poussée (HEAD identifié), sa description, le ticket, la doctrine du dépôt (ADR, specs, conventions) |
| **Sorties** | Rapport consolidé, matrice de couverture, proposition de lots, brouillons de tickets de dette ; après go, un post résumé et un fil par lot sur la PR |
| **Gate** | **H6** : rien n'est publié ni créé sans go |

**Ce que fait l'agent**

1. **Fixe l'état revu** : récupère la branche distante et inscrit le SHA revu en tête du rapport. On ne revoit jamais un arbre local que personne d'autre ne voit.
2. **Établit le périmètre de travail** : base du diff, modules concernés, traitement du préexistant. Ce qui manque est **demandé** avant de briefer les relecteurs (P3).
3. **Relève la doctrine** : ADR, specs, conventions, ticket, messages de commit, fichier d'instructions du dépôt (P12, G2).
4. **Demande la délégation** selon les surfaces touchées :
   - code back → `review-back` ; code front → `review-front` ;
   - **toujours** → `review-security`, `review-architecture`, `review-tests` ;
   - contrat touché (endpoint, client généré, message asynchrone, identité, migration) → `review-integration` ;
   - CI ou manifests de déploiement → `review-platform`.
5. Chaque relecteur est **neuf** et reçoit un briefing **sans conclusion attendue** (P9) : périmètre et faits, jamais « vérifie surtout X ».
6. **Consolide** : contrôle des matrices (P10), dédoublonnage, convergences, arbitrage des sévérités, rapport en trois sections (dans le périmètre / hors périmètre / transverse).
7. **Présente à l'architecte** : verdict, matrice consolidée, **proposition de lots** (un lot = un ensemble de findings qui se corrigent ensemble), brouillons de tickets pour la dette.
8. **Après go** : publie sur la PR un **post résumé** (informatif, aucune action attendue) puis **un fil par lot**, chacun traitable séparément. En l'absence de connecteur, il rend les textes prêts à coller et le dit (P15).

**Pièges**

- Demander une revue avant d'avoir poussé.
- Mettre sa conclusion dans la demande (« regarde surtout le N+1 dans X ») : la revue confirme au lieu de découvrir.
- Publier des findings non relus : chaque finding publié engage l'architecte (P13).

Détail : [09 — Revue de code assistée](09-revue-de-code-assistee.md). Gabarits : [modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md), [modeles/modele-finding.md](modeles/modele-finding.md), [modeles/modele-matrice-de-couverture.md](modeles/modele-matrice-de-couverture.md), [modeles/modele-post-de-lot.md](modeles/modele-post-de-lot.md).

---

## 14. Étape 9, correction par lots

| | |
|---|---|
| **Qui** | Le développeur auteur de la PR |
| **Agent** | `review-fix` (skill `review-thread-fix`) pour **un fil à la fois** ; il délègue l'écriture à `implementer` |
| **Entrées** | Un fil de lot publié (demande littérale, findings, contrat de mise en œuvre) |
| **Sorties** | Commits de correction (`Corrige: <id>`), réponse au fil |
| **Gate** | **H7** : plan de correction validé **avant** le code, résumé validé **avant** commit, push et réponse |

**La boucle d'un fil**

1. Lire la demande **littérale** du relecteur et les réponses déjà postées.
2. Identifier les règles d'architecture et les décisions qui bornent la solution (P12).
3. Proposer un **plan de correction** → **validation obligatoire**.
4. Vérifier que le plan couvre chaque point de la demande, **avant** de coder.
5. Implémenter (TDD, P7).
6. Vérifier le **code réellement écrit** : demande satisfaite, contraintes respectées, build, tests et lint verts après la dernière modification.
7. Itérer jusqu'à zéro écart.
8. **Résumer** : changements, réponse à chaque point, preuves, message de commit proposé, texte de réponse au fil → **validation obligatoire**.
9. Le développeur commite, pousse et répond (ou l'autorise explicitement pour ce fil).

**Règles**

- Traiter les lots **dans l'ordre publié** ; ne pas rouvrir une option écartée par l'architecte.
- Un **désaccord** avec le contrat de mise en œuvre se dit **dans le fil, avant** de coder.
- Un footer `Corrige: <id>` par finding fermé ; `Refs: PROJ-n` pour le ticket.
- Réponse au fil : **fait** (commits cités) · **écarté** (raison) · **question**.
- Un fil se résout quand chaque finding a son commit ou un écartement motivé.

Gabarits : [modeles/modele-reponse-fil-de-revue.md](modeles/modele-reponse-fil-de-revue.md), [modeles/modele-fichier-de-correction.md](modeles/modele-fichier-de-correction.md).

---

## 15. Étape 10, re-review et merge

| | |
|---|---|
| **Qui** | L'architecte (re-review et approbation), la CI (verdict), le développeur ou l'intégrateur (merge) |
| **Agent** | `review-coordinator` pour la re-review |
| **Entrées** | Le nouveau HEAD poussé, la liste des findings et leurs commits `Corrige:` |
| **Sorties** | Rapport de passe suivante (identifiants préfixés `P2-…`, `P3-…`), approbation, merge |
| **Gate** | **H8** |

- La re-review porte sur le **diff entier**, pas seulement sur les lignes corrigées : une correction peut casser ailleurs.
- Le suivi `id ↔ Corrige:` montre ce qui est fermé ; la demande de vérification de non-régression est **dite comme telle** dans le briefing.
- Il peut y avoir **plusieurs passes**. Préfixez les identifiants par la passe (`P2-SEC-1`) pour ne jamais confondre deux findings.
- Condition de merge recommandée, **outillée** dans la forge (G5) : au moins une approbation humaine, CI verte, aucun 🔴 bloquant ouvert dans le périmètre (ni de sécurité).

**Piège** : merger sur une approbation donnée avant la dernière passe de corrections. Configurez la forge pour invalider les approbations à chaque nouveau push, si elle le permet.

---

## 16. Étape 11, déploiement GitOps

| | |
|---|---|
| **Qui** | La CI publie ; l'outil de déploiement GitOps applique ; un humain promeut |
| **Agent** | **Aucun** (G3) |
| **Entrées** | Le merge sur la branche cible |
| **Sorties** | Un artefact versionné dans le registre d'artefacts ; l'environnement le plus bas mis à jour |
| **Gate** | **H9** pour chaque environnement supérieur |

1. Le pipeline de la branche cible rejoue **tous** les contrôles.
2. S'ils sont verts, il publie un artefact versionné (SemVer, ou version dérivée du SHA) dans le registre d'artefacts.
3. L'outil de déploiement GitOps détecte la nouvelle version dans le dépôt de déploiement et l'applique sur l'environnement le plus bas (intégration, recette…).
4. Les environnements supérieurs sont promus par **PR dans le dépôt de déploiement**, revue et mergée par un humain.

**Ce qu'aucun agent ne fait jamais** : commande directe sur l'orchestrateur de conteneurs, synchronisation forcée, modification d'un secret dans le coffre à secrets. Un agent qui en propose une se voit refuser la commande.

---

## 17. Étape 12, après le merge

| Suite | Qui | Comment |
|---|---|---|
| Tickets de dette relevée | Architecte (go), `review-coordinator` (brouillons) | Brouillons prêts, marqués « à raffiner avant d'entrer au backlog », recherche de doublons au moment du go, étiquette commune (ex. `issu-de-revue`) |
| Qualification des findings | Architecte | Chaque finding est qualifié **confirmé** ou **faux positif** après vérification humaine : c'est la mesure de qualité du dispositif (G6) |
| Mise à jour du ticket | Développeur | L'agent propose le texte, l'humain l'envoie (P1) |
| Documentation | Développeur, architecte, avec `spec-writer` et les skills `migration-note`, `user-doc`, `adr` | Dans `docs/specs/…`, `docs/migrations/`, `docs/user-guides/`, `docs/adr/` du dépôt, ou en brouillon dans la base documentaire |
| Mesure d'équipe | Responsable désigné, skill `team-metrics` | Tendances d'équipe (délai de cycle, passes de revue, findings confirmés / faux positifs), **jamais** d'évaluation individuelle |
| Amélioration de la doctrine | Mainteneur du dépôt de doctrine | Un finding de découverte récurrent devient un item de plancher, formulé en question, par PR dans le dépôt de doctrine (G1, G6) |

Gabarit : [modeles/modele-ticket-issu-de-revue.md](modeles/modele-ticket-issu-de-revue.md).

---

## 18. Les variantes du parcours

| Variante | Ce qui change par rapport au parcours standard | Ce qui ne change pas |
|---|---|---|
| **Bug urgent** (production impactée) | Triage court ; `bug-fix` directement si la cause est connue ; revue formelle ciblée (au minimum sécurité et la dimension touchée), complétée après coup si besoin ; promotion accélérée selon votre procédure d'urgence | Le **test de reproduction** reste obligatoire ; commit, push, merge et promotion restent humains ; la CI reste verte |
| **Spike, question ouverte** | `brainstorm` → décision humaine → éventuellement ADR et spec (`spec-writer`) → stories. Le code éventuel est jetable, dans une branche dédiée jamais mergée | La recommandation reste une proposition ; la décision est écrite |
| **Changement de CI** | `ci-change` : reformule l'intention, implémente (skill `ci-pipeline`), valide localement ce qui peut l'être, **annonce les effets** (pipelines touchés, durée), prépare branche et commits après validation ; revue formelle avec `review-platform` | Tout gate affaibli est signalé **en gras** ; la PR est humaine |
| **Changement de déploiement** | `ops-change` : modifie les manifests (skills `deployment-manifests`, `gitops`), valide **par rendu** pour chaque environnement, produit le **diff de rendu** avant/après, annonce champs immuables et effets de synchronisation | **Aucune commande sur un environnement** ; seul l'outil GitOps applique (G3) |
| **Audit ou campagne** | `repo-audit`, `bug-hunter`, `portfolio-audit` : annoncent plan et coût, **attendent la confirmation**, rendent des findings tous d'origine « préexistant » avec une section « non couvert » ; les tickets ne sont créés qu'après validation | Lecture seule sur le code ; brouillons étiquetés |
| **Documentation seule** | `spec-writer` et skills de documentation ; revue par un humain du domaine ; CI réduite aux contrôles de forme (liens, Markdown, diagrammes) | PR, revue, merge humains |

---

## 19. Exemple complet, PROJ-123 sur Atlas

> **Exemple fictif.** Exemplia édite Atlas, une application web de gestion avec trois modules : clients, catalogue, facturation. Les personnes sont désignées par leur rôle. Les SHA sont fictifs.

### 19.1 Le besoin

La PO constate que les gestionnaires annulent des factures entières pour corriger une seule ligne, puis les réémettent. Elle demande à `story-writer` de transformer ce besoin en stories. L'agent propose trois stories ; la troisième (« notifier le client par courriel ») dépend d'un module absent du périmètre, il le signale. Il pose deux questions : *un avoir partiel peut-il dépasser le montant restant dû ?* et *qui a le droit d'émettre un avoir ?* La PO répond (« non, jamais » ; « les gestionnaires de l'entité qui a émis la facture ») et valide la story 1 seule. Elle est créée en brouillon : **PROJ-123 — Émettre un avoir partiel sur une facture validée**, avec quatre critères d'acceptation en Gherkin.

### 19.2 Triage et plan

La développeuse ouvre une session avec `ticket-triage`. Le rapport :

- localise `src/facturation/` (domaine, API, persistance) et `web/facturation/` (écran de détail d'une facture) ;
- repère un code similaire : l'annulation totale existante ;
- identifie quatre risques : nouvelle table (migration), nouvel endpoint (contrat d'API), événement « avoir émis » consommé par le module clients (message asynchrone), contrôle d'accès par entité ;
- propose un plan en quatre tranches et une question : *l'avoir partiel doit-il être numéroté dans la même séquence que les factures ?*

La développeuse vérifie deux fichiers cités, pose la question à l'architecte, qui renvoie vers l'ADR « numérotation des pièces comptables » : séquence distincte pour les avoirs. **Plan validé avec cette précision** (gate H2).

### 19.3 Implémentation

Branche `feat/PROJ-123-avoir-partiel`, session avec `feature-implement`. Plan de tranches validé (H3) :

| Tranche | Test rouge qui la pilote | Critère couvert |
|---|---|---|
| T1 — Contrat d'API | « POST sur la ressource avoir d'une facture validée renvoie 201 et la représentation de l'avoir » | CA1 |
| T2 — Règle du domaine | « un avoir dont le montant dépasse le restant dû est refusé » | CA2, CA3 |
| T3 — Persistance et numérotation | « deux avoirs successifs reçoivent deux numéros consécutifs de la séquence des avoirs » | CA4 |
| T4 — Interface | « le formulaire d'avoir affiche le restant dû et bloque la saisie au-delà » | CA2 côté interface |

Pendant T2, l'agent pose une question (P2) : placer la règle dans l'entité Facture, dans le gestionnaire de commande, ou dans le validateur d'entrée ? Il recommande l'entité (invariant du domaine). La développeuse répond « entité, sans renommer la méthode publique existante ». Chaque tranche est écrite par un `implementer` neuf, relue en deux temps. Le résumé final : 4 critères couverts, 1 dette relevée (le module facturation lit directement la table des clients), 4 commits proposés.

### 19.4 Self-review, commits, PR

`self-review` corrige deux noms non conformes aux conventions et un test qui n'avait pas d'assertion sur le message d'erreur ; il laisse à décision un libellé d'erreur visible par l'utilisateur et liste la dette. La développeuse relit le diff, commite (quatre commits `feat(facturation): …` avec `Refs: PROJ-123`), pousse et ouvre la **PR n° 42**. La CI passe au vert en quarante minutes.

### 19.5 Revue formelle, passe 1

L'architecte lance `review-coordinator` sur la PR n° 42, HEAD `a1b2c3d`. Sept relecteurs neufs. Rapport consolidé :

| ID | Sévérité | Constat | Origine |
|---|---|---|---|
| SEC-1 | 🔴 bloquant | Le contrôle d'accès vérifie le rôle mais pas l'entité : un gestionnaire d'une autre entité peut émettre un avoir sur une facture qui n'est pas la sienne | périmètre |
| ARCH-1 | 🟠 majeur | La vérification du restant dû est dupliquée dans le gestionnaire de commande alors que l'entité la porte | périmètre |
| BACK-1 | 🟠 majeur | Montants convertis en nombre à virgule flottante lors du calcul du restant dû : erreurs d'arrondi possibles | périmètre |
| TEST-1 | 🟡 mineur | Le cas limite « avoir égal au restant dû » n'est pas testé | périmètre |
| INT-1 | 🟠 majeur | L'événement « avoir émis » est publié avant la validation de la transaction : un consommateur peut recevoir un avoir qui n'existe pas | périmètre |
| FRONT-1 | 🟡 mineur | Le message d'erreur du formulaire n'est pas annoncé aux technologies d'assistance (WCAG) | périmètre |
| BACK-2 | 🟡 mineur | Un journal applicatif contient le nom du client (donnée personnelle) | périmètre |
| ARCH-2 | 🟠 majeur | Le module facturation lit directement la table du module clients | préexistant |

Proposition de lots : **L1** (SEC-1) · **L2** (ARCH-1, BACK-1, TEST-1 : même zone, même cause) · **L3** (INT-1) · **L4** (FRONT-1, BACK-2). ARCH-2 : hors périmètre, brouillon de ticket.

L'architecte valide (H6) avec deux décisions :

- **L3 écarté par décision** : la publication transactionnelle demanderait un mécanisme d'outbox que l'équipe n'a pas encore ; le risque est couvert par la réconciliation quotidienne existante et le consommateur est idempotent. La décision est **écrite** dans le fil du lot (raison, risque accepté, condition de réexamen) et donne lieu à un ADR court. Le fil est résolu **sans commit**.
- **ARCH-2 transformé en ticket** : **PROJ-131 — Remplacer la lecture directe de la table clients par l'API du module clients**, créé en brouillon avec l'étiquette commune et le marqueur « à raffiner ».

Publication : un post résumé, puis un fil par lot (L1, L2, L3, L4).

### 19.6 Correction par lots

La développeuse traite les fils dans l'ordre avec `review-fix`. Pour L1, le plan proposé ajoute la vérification d'entité dans la politique d'accès existante et deux tests (refus pour une autre entité, accès pour la bonne) ; elle valide, l'agent implémente, vérifie, résume. Elle commite :

```text
fix(facturation): vérifie l'entité émettrice avant d'émettre un avoir

Corrige: SEC-1
Refs: PROJ-123
```

L2 produit un commit `refactor(facturation): …` avec trois footers (`Corrige: ARCH-1`, `Corrige: BACK-1`, `Corrige: TEST-1`). L4 produit deux commits. Chaque fil reçoit la réponse validée : *fait*, commits cités.

### 19.7 Passes 2 et 3

**Passe 2**, HEAD `e4f5a6b`, diff entier, avec une demande explicite de non-régression sur SEC-1, ARCH-1, BACK-1, TEST-1, FRONT-1, BACK-2. Tous sont fermés. Un nouveau finding apparaît : **P2-SEC-1** 🟡 mineur — la réponse de refus distingue « facture inexistante » et « facture d'une autre entité », ce qui permet de deviner l'existence de factures. Le lot **L1 est rouvert** ; la correction (réponse identique dans les deux cas) part en un commit `Corrige: P2-SEC-1`.

**Passe 3**, HEAD `9c8d7e6` : aucun finding bloquant ni majeur ; une ⚪ suggestion de nommage que la développeuse écarte avec raison. L'architecte approuve, la CI est verte, la PR n° 42 est mergée.

### 19.8 Déploiement et après

Le pipeline de la branche cible publie l'artefact ; l'outil GitOps le déploie sur l'environnement de recette. La PO vérifie les critères en recette. Une semaine plus tard, l'équipe promeut par PR dans le dépôt de déploiement. L'architecte qualifie les findings : 8 confirmés, 0 faux positif ; INT-1 est noté « confirmé, écarté par décision ». La développeuse fait rédiger une note de migration (nouvelle table, séquence de numérotation) et la PO fait rédiger la page de guide utilisateur. Lors de la rétrospective, l'équipe constate que le contrôle d'accès par entité a été manqué deux fois ce trimestre : l'item « le contrôle d'accès vérifie-t-il l'appartenance de la ressource, pas seulement le rôle ? » est ajouté au plancher de `security-checklist` par PR dans le dépôt de doctrine (G6).

### 19.9 Ce que l'exemple montre

- Le parcours n'est pas linéaire : **trois passes**, chacune sur un SHA précis.
- Chaque correction est **traçable** : finding → lot → fil → commit `Corrige:` → SHA.
- Un lot peut être **écarté par décision**, à condition que la décision soit écrite et motivée.
- Le préexistant ne gonfle pas la PR : il devient un **ticket**.
- Les identifiants préfixés par la passe (`P2-SEC-1`) évitent toute confusion.
- La boucle se ferme par la **mesure** et l'amélioration du plancher.

---

## 20. Durées et points d'attente

Les durées dépendent de votre outillage et de votre organisation ; ce sont des ordres de grandeur pour repérer les goulots.

| Attente | Ordre de grandeur | Comment la réduire |
|---|---|---|
| Réponse du PO à une question de triage | De quelques minutes à plusieurs jours — **bloquant** | Tickets précis dès le départ : exemples, cas limites, hors périmètre |
| Triage par l'agent | Quelques minutes | — |
| Validation du plan | Quelques minutes | Rapport de triage au format fixe |
| Implémentation d'une tranche | De quelques minutes à quelques dizaines de minutes | Tranches petites et indépendantes |
| Pipeline de CI | De quelques minutes à quelques heures selon votre CI | Cache, parallélisation, jobs ciblés par chemins ; ne pas pousser à chaque micro-changement |
| Revue formelle par les agents | De quelques minutes à quelques dizaines de minutes | PR mono-sujet, de taille raisonnable |
| Tri de la revue par l'architecte | De quelques dizaines de minutes à une demi-journée | Lots bien proposés, findings auto-portants |
| Correction d'un lot | De quelques minutes à quelques heures | Lots cohérents (une cause, une zone) |
| Promotion vers un environnement supérieur | Selon votre calendrier de mise en production | Petites versions fréquentes |

---

## 21. Ce qui peut mal tourner

| Symptôme | Cause probable | Que faire |
|---|---|---|
| L'agent code avant que le plan soit validé | Gate sauté, consigne trop pressante, agent mal configuré | Interrompre, revenir au plan ; vérifier que l'agent de triage est bien en lecture seule |
| L'agent « devine » une règle métier | Ticket incomplet, P2 non appliqué | Exiger la liste des questions ; les poser au PO |
| Test vert du premier coup | Le test ne teste rien | Le faire échouer volontairement ; revoir l'assertion |
| Diff qui mélange correctif et fonctionnalité | Sujet mal cadré | Scinder en deux branches avant la PR |
| La revue signale un choix déjà tranché | Doctrine introuvable par les agents | Déclarer l'emplacement des ADR, specs et conventions dans le fichier d'instructions du dépôt (G2) ; qualifier le finding en faux positif |
| La revue porte sur du code non poussé | État revu non fixé | Exiger le SHA poussé en tête de rapport |
| Une correction casse ailleurs | Re-review limitée aux lignes corrigées | Re-review du **diff entier** |
| Le connecteur vers la forge ou l'outil de ticketing est indisponible | Réseau, jeton expiré | Mode dégradé (P15) : préparation locale, étapes manuelles listées, et l'agent le déclare |
| Pipelines qui s'empilent sans aboutir | Pushs trop fréquents, CI sérialisée | Grouper les commits ; annuler les pipelines obsolètes |
| Fils de revue traités dans le désordre | Lots interdépendants | Respecter l'ordre publié ; signaler une dépendance dans le fil |
| Findings jamais qualifiés | Pas de responsable de la mesure | Désigner qui qualifie ; en faire une étape de la définition de « terminé » |
| Agents qui lisent une copie locale périmée de la doctrine | Doctrine non distribuée | Distribution depuis le dépôt de doctrine, version épinglée par projet (G1) |

---

## 22. Adapter à votre contexte

Le parcours ci-dessus est la **cible**. Voici les principaux points de variation et les décisions à prendre.

### 22.1 Petite équipe

- Le rôle d'architecte est tenu par un développeur senior, ou **tourne** entre les membres. La règle qui compte : l'auteur de la PR n'approuve jamais sa propre PR.
- Les gates H2 et H3 peuvent être tenus par le développeur seul ; H6 et H8 exigent une seconde personne.
- Recommandation : garder la revue formelle multi-regards même à deux ; c'est elle qui compense le manque de relecteurs humains.

### 22.2 Équipe dans un secteur régulé

- **Traçabilité** : conserver les rapports de revue (`docs/reviews/`), les décisions d'écartement et les journaux de mandat d'autonomie, rattachés au ticket.
- **Double approbation** sur les modules sensibles ; séparation des rôles entre auteur, approbateur et personne qui promeut en production.
- **Confidentialité** : vérifier quelles données quittent le poste ou l'entreprise lorsqu'un agent lit du code ou un ticket ; voir [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) (RGPD, AI Act, ISO 27001).
- Recommandation : traiter les rapports produits par l'IA comme des pièces du dossier qualité, au même titre que les rapports de tests.

### 22.3 Monorepo

- Le **périmètre de livraison** se déclare par chemins (dossiers des modules touchés) : c'est ce qui permet aux relecteurs de distinguer le périmètre du préexistant.
- CI sélective par chemins, avec un pipeline complet sur la branche cible.
- Les coutures entre modules (contrats internes) relèvent de `review-integration` même au sein d'un seul dépôt.

### 22.4 Absence de CI

- P14 ne peut pas s'appliquer : les preuves deviennent **locales** (commandes et résultats bruts cités dans la description de PR), et c'est **déclaré** (P15).
- Recommandation forte : mettre en place une CI minimale (build, tests, lint) avant d'étendre l'usage des agents ; sans elle, les agents produisent plus vite du code que l'équipe ne peut vérifier.

### 22.5 Autres variations

| Situation | Décision à prendre | Options | Recommandation |
|---|---|---|---|
| Pas de connecteur vers l'outil de ticketing | Comment l'agent lit le ticket | Texte collé · export · connecteur à mettre en place | Texte collé au départ ; connecteur en lecture seule ensuite |
| Forge sans fils de discussion structurés | Où publier les lots | Commentaires de PR · fichier de revue versionné · ticket par lot | Fichier `docs/reviews/…` versionné, lien depuis la PR |
| Développement sur la branche principale (trunk-based) | Où placer les gates | Revue avant merge sur branches très courtes · revue après coup | Branches de quelques heures, mêmes gates ; la revue formelle sur les changements à risque |
| Pas de déploiement GitOps | Qui applique | Pipeline de déploiement · opération manuelle | Pipeline déclenché par un humain ; jamais par un agent (G3 reste valable) |
| Équipe sans PO dédié | Qui répond aux questions métier | Responsable produit côté client · développeur référent | Désigner nommément le décideur métier par ticket |
| Revue formelle coûteuse en temps de calcul | Quand la déclencher | À chaque PR · au-dessus d'un seuil de risque · à la demande | À la demande, sur toute PR qui touche un contrat, la sécurité ou les données ; self-review systématique |

---

## 23. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) — les principes P1 à P15 et G1 à G6
- [02 — Lexique](02-lexique.md) — gate, tranche, finding, lot, posture, worktree
- [04 — Catalogue des agents](04-catalogue-des-agents.md) et [05 — Catalogue des skills](05-catalogue-des-skills.md)
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md) — les gestes au quotidien
- [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md) — le texte à envoyer à chaque étape
- [09 — Revue de code assistée](09-revue-de-code-assistee.md)
- [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md)
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md)
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md)
- [modeles/README.md](modeles/README.md) — tous les gabarits

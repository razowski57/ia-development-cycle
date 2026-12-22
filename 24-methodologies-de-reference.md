# 24 — Méthodologies de référence : situer ce guide parmi les approches connues

> **À qui s'adresse ce document** : responsable de la démarche, architectes, mainteneurs de la doctrine, et toute personne qui se demande « est-ce que ça existe déjà ailleurs ? ».
> **Ce que vous saurez après l'avoir lu** : quelles méthodologies publiques ressemblent à ce guide, ce qu'elles ont en commun avec lui et ce qui les distingue, ce qu'on peut leur emprunter, sur quelles pratiques classiques tout cela repose, et comment choisir ou combiner.
> **Temps de lecture** : 30 minutes.
> **État** : décembre 2026. Ces méthodologies évoluent vite ; vérifiez leur documentation officielle avant de vous y référer.

> **Note sur la neutralité.** Le reste du guide ne nomme aucun éditeur ni aucune plateforme. Ce document est la **seule exception** : il cite des méthodologies publiques, dont certaines sont portées par des éditeurs, **uniquement comme références bibliographiques**. Le guide n'en dépend pas : vous pouvez l'appliquer sans adopter aucune d'elles.

## Sommaire

1. [Résumé](#1-résumé)
2. [Vue d'ensemble comparative](#2-vue-densemble-comparative)
3. [Subagent-Driven Development et la bibliothèque Superpowers](#3-subagent-driven-development-et-la-bibliothèque-superpowers)
4. [BMAD Method](#4-bmad-method)
5. [AI-DLC](#5-ai-dlc)
6. [Spec-Driven Development](#6-spec-driven-development)
7. [Correspondance concept par concept](#7-correspondance-concept-par-concept)
8. [Les pratiques classiques sous-jacentes](#8-les-pratiques-classiques-sous-jacentes)
9. [Ce que ce guide apporte en plus](#9-ce-que-ce-guide-apporte-en-plus)
10. [Ce que nous recommandons d'emprunter](#10-ce-que-nous-recommandons-demprunter)
11. [Choisir ou combiner](#11-choisir-ou-combiner)
12. [Le contre-modèle : le développement à l'intuition](#12-le-contre-modèle--le-développement-à-lintuition)
13. [Adapter à votre contexte](#13-adapter-à-votre-contexte)
14. [Références](#14-références)
15. [Pour aller plus loin](#15-pour-aller-plus-loin)

---

## 1. Résumé

- **Aucune méthodologie publique ne couvre tout ce guide**, mais quatre en sont très proches :
  - **Subagent-Driven Development** (bibliothèque *Superpowers*) : un sous-agent neuf par tâche, revue en deux temps, TDD strict. C'est l'**ancêtre le plus direct** du cœur d'implémentation de ce guide.
  - **BMAD Method** : des agents calqués sur les **rôles d'une équipe agile** (analyste, PM, PO, architecte, développeur, QA), le ticket comme spécification.
  - **AI-DLC** (*AI-Driven Development Life Cycle*) : l'IA **planifie, questionne, puis agit après validation humaine**, avec des portes de vérification entre phases et une montée en autonomie par incréments.
  - **Spec-Driven Development (SDD)** : la **spécification d'abord**, une « constitution » du projet, des tâches petites et testables, des contrôles de cohérence entre artefacts.
- En une phrase, ce guide est : **Spec-Driven + Subagent-Driven + TDD, encadrés par une gouvernance d'entreprise, un protocole de revue multi-dimensions et une démarche d'adoption.**
- Il repose sur des pratiques bien plus anciennes : TDD et *Extreme Programming*, agilité, revue par les pairs, moindre privilège, *jidoka*, défense en profondeur, DevSecOps, ADR, GitOps.
- Ses apports propres sont surtout côté **revue** (plancher et matrice de couverture, origine des défauts, lots de correction) et **gouvernance** (doctrine versionnée et épinglée, évaluation des agents).

---

## 2. Vue d'ensemble comparative

| Critère | Subagent-Driven Dev. | BMAD Method | AI-DLC | Spec-Driven Dev. | **Ce guide** |
|---|---|---|---|---|---|
| Unité de découpage des agents | Tâche du plan | Rôle d'équipe agile | Peu d'agents polyvalents | Commande par phase | **Métier technique + dimension de revue** |
| Point d'entrée | Brainstorming | Clarifier l'intention | Intention, idéation | Constitution puis spec | Ticket → triage |
| Contrôle humain | Validation du design et du plan | Validations formelles aux étapes | Approbation à chaque étape | Points de contrôle entre phases | **Gates sur tous les gestes irréversibles (P1)** |
| Règle « demander avant d'agir » | Oui (questions avant de construire) | Oui (hypothèses signalées) | **Principe central** | Oui (étape *clarify*) | **Oui (P2, P3)** |
| TDD | **Strict** | Selon configuration | Tests générés | Recommandé dans les tâches | **Strict (P7)** |
| Contexte frais par tâche | **Oui** | Par story | Contexte persistant partagé | Par phase | **Oui (P9)** |
| Revue de code | Deux temps par tâche + revue finale | Revue de code par agent | Contrôles qualité | Analyse de cohérence, convergence | **Multi-dimensions, matrice, lots, origine** |
| Sécurité | Peu détaillée | Revue par l'architecte | Contrôles NFR | Peu détaillée | **Canon dédié, bloquant même préexistant** |
| Gouvernance de la doctrine | Écriture de skills testée | Personnalisation des agents | Apprentissage contrôlé des règles | Constitution versionnée | **Dépôt de doctrine, SemVer, évaluations** |
| Adoption en entreprise | Non traitée | Organisation d'équipe | Autonomie par incréments | Non traitée | **Feuille de route, maturité, mesure** |
| Horizon d'autonomie | Autonomie dans le plan | Humain dans la boucle | **Vers plus d'autonomie** | Humain vérifie chaque phase | **Humain décide, autonomie bornée par mandat** |

---

## 3. Subagent-Driven Development et la bibliothèque Superpowers

### 3.1 En deux phrases

Une bibliothèque open source de skills qui impose une méthode de travail à un agent de code : comprendre avant de construire, planifier en petites tâches, exécuter chaque tâche dans un sous-agent neuf, revoir en deux temps, tester d'abord. Le développement piloté par sous-agents (*Subagent-Driven Development*) en est la pièce maîtresse.

### 3.2 Déroulé

1. **Brainstorming** : questions pour faire émerger l'intention réelle, reformulation pour correction, document de design pour les gros sujets.
2. **Isolation** : un espace de travail git séparé (worktree) sur une branche dédiée, avec vérification d'une base de tests saine.
3. **Plan** : découpage en tâches de quelques minutes, chacune avec ses fichiers, ses interfaces et ses vérifications.
4. **Exécution** : un **sous-agent neuf par tâche**, puis une **revue en deux temps** (conformité à la spec, puis qualité) par un relecteur en lecture seule ; boucle de correction **bornée** (coupe-circuit après un nombre fixe de tours).
5. **TDD** strict : un code écrit avant son test est supprimé.
6. **Vérification avant de déclarer « fait »** : sortie fraîche des commandes.
7. **Revue finale** de la branche, puis merge ou PR.

### 3.3 Ce qu'elle partage avec ce guide

Presque tout le cœur d'implémentation ([10](10-tdd-et-implementation-par-tranches.md)) : contexte frais (P9), revue en deux passes, loi d'airain du TDD (P7), preuve avant affirmation (P11), et des skills qu'on écrit et qu'on teste comme du code.

### 3.4 Ce qui diffère

- Elle est pensée pour **une personne et sa session**, pas pour une organisation : pas de dépôt de doctrine partagé, pas de rôles d'équipe, pas de gouvernance.
- La revue y est **par tâche** ; elle ne prévoit ni dimensions spécialisées, ni matrice de couverture, ni publication sur la forge, ni gestion de la dette.

### 3.5 À emprunter

- Le **coupe-circuit** des boucles de correction (voir §10).
- La discipline « **lire le skill avant de répondre** », injectée au démarrage de session.
- L'écriture des skills **pilotée par des tests** (scénarios qui doivent faire échouer un agent sans le skill).

---

## 4. BMAD Method

### 4.1 En deux phrases

Méthode open source d'« Agile AI-Driven Development » : des agents incarnent les rôles d'une équipe agile et se transmettent le travail par des documents. Le ticket (initiative, epic, story) est la **source de vérité** que chaque session relit.

### 4.2 Déroulé

Quatre activités, non séquentielles, à l'échelle du besoin :

| Activité | Question | Agents typiques |
|---|---|---|
| Clarifier | Pourquoi le construire, est-ce que ça vaut le coup ? | Analyste |
| Planifier | Quoi exactement, comment, dans quel ordre ? | PM, PO, UX, architecte |
| Construire et vérifier | Est-ce que ça marche comme prévu ? | Développeur, revue de code, tests |
| Apprendre et ajuster | Que faut-il changer ? | Rétrospective, PO |

Points saillants : stories très détaillées qui embarquent tout le contexte nécessaire au développeur ; hypothèses **signalées** pour revue humaine ; un développement s'arrête à « construit », **seul un humain marque « terminé »** ; validations formelles en organisation ; discussion à plusieurs agents pour les décisions ; critique indépendante d'un brouillon.

### 4.3 Ce qu'elle partage avec ce guide

Agents spécialisés à périmètre borné (P6), humain qui décide (P1), décisions écrites et réutilisées (P12), stories avec critères d'acceptation, rétrospectives.

### 4.4 Ce qui diffère

- Les agents imitent des **rôles humains** (analyste, PM, Scrum Master…). Ce guide découpe plutôt par **métier technique** (triage, implémentation, revue) et par **dimension de revue**, avec des **droits minimaux** par agent : séparation lecture/action (P4), workers en lecture seule.
- Le protocole de revue, la sécurité et la gouvernance de la doctrine y sont moins formalisés.

### 4.5 À emprunter

- **« Construit » n'est pas « terminé »** : seul un humain clôt une story.
- La **discussion multi-agents** sur une décision, en complément de `brainstorm`.
- La **critique indépendante** d'un brouillon de spec avant validation.

---

## 5. AI-DLC

### 5.1 En deux phrases

Méthodologie publiée en 2025 qui fait de l'IA l'initiatrice des workflows du cycle de développement, selon un schéma répété : **l'IA propose un plan, pose des questions, puis n'exécute qu'après validation humaine**. Des workflows open source, indépendants du harnais, l'outillent.

### 5.2 Déroulé

- **Phases** : idéation, inception (exigences, découpage en unités de travail), construction (design de domaine, code, tests), opération (déploiement, observabilité, incidents).
- **Rituels collectifs** : élaboration et construction « en mob » (toute l'équipe valide en direct les propositions de l'IA).
- **Vocabulaire** : *intent* (intention), *unit* (unité de travail, proche d'un epic ou d'un sous-domaine), *bolt* (itération courte, en heures ou jours).
- **Portes de vérification** entre phases : présence des artefacts, **traçabilité** (chaque exigence liée à une story), cohérence.
- **Contexte persistant** dans le dépôt, fichiers de règles (« steering »), journal d'audit des décisions.
- Sa seconde version formalise :
  - un **modèle en trois compartiments** pour chaque tâche : *quoi* (entrées / sorties), *comment savoir que c'est juste* (post-conditions vérifiables), *qu'a-t-on appris* (règles candidates) ;
  - des **boucles d'auto-correction avec condition d'arrêt** (nombre d'itérations ou budget, puis escalade à l'humain) ;
  - une **autonomie gagnée par incréments sûrs**, au fur et à mesure que les règles deviennent vérifiables ;
  - « pas de délégation cachée » : les agents ne lancent pas d'autres agents, c'est le coordinateur qui orchestre.

### 5.3 Ce qu'elle partage avec ce guide

La règle du doute (P2, P3) comme principe central, les gates humains, la traçabilité exigence → story → test, la persistance des décisions dans le dépôt (G2), l'apprentissage contrôlé des règles (G6), la délégation orchestrée par la session principale.

### 5.4 Ce qui diffère

- **Peu d'agents polyvalents** (une « petite mob ») plutôt que des spécialistes : AI-DLC estime que trop de spécialistes recréent des chaînes de passation. Ce guide fait le choix inverse **pour la revue** (indépendance des regards, P9) et le justifie par le biais de confirmation.
- Un horizon explicite d'**autonomie croissante**. Ce guide garde l'humain sur les gestes irréversibles et n'accorde l'autonomie que par **mandat explicite et journalisé**.

### 5.5 À emprunter

- Les **trois compartiments** pour écrire un skill : ce qu'il produit, comment on vérifie, ce qu'on apprend.
- Les **conditions d'arrêt** de toute boucle d'auto-correction.
- Les **portes de vérification automatiques** de traçabilité entre phases.
- Le **journal d'audit** des décisions prises par les agents.

---

## 6. Spec-Driven Development

### 6.1 En deux phrases

Approche (outillée notamment par un kit open source publié en 2025) où la **spécification pilote l'implémentation** au lieu d'être écrite puis oubliée. Chaque phase produit un artefact Markdown vérifié avant de passer à la suivante.

### 6.2 Déroulé

| Étape | Rôle | Artefact |
|---|---|---|
| Constitution | Principes du projet, contre lesquels tout le reste est évalué | `constitution.md` |
| Spécifier | Le quoi et le pourquoi, sans la technique | `spec.md` |
| Clarifier | Quelques questions ciblées sur ce qui est sous-spécifié | `spec.md` enrichie |
| Planifier | La technique : stack, architecture, contraintes | `plan.md` |
| Checklist | « Tests unitaires des exigences » : la spec est-elle complète et cohérente ? | `checklists/` |
| Tâches | Découpage ordonné par dépendances, parallélisable | `tasks.md` |
| Analyser | Contrôle de cohérence **en lecture seule** entre spec, plan et tâches | Rapport |
| Implémenter | Exécution des tâches, avec la checklist comme barrière | Code |
| Converger | Vérifie le code contre spec, plan et tâches, ajoute les tâches manquantes | `tasks.md` complétée |

### 6.3 Ce qu'elle partage avec ce guide

La constitution est l'équivalent du **fichier d'instructions du dépôt et de la doctrine** (G1, G2). Clarifier avant de planifier, c'est la **règle du doute**. Les tâches petites et testables correspondent aux **tranches**. La relecture humaine se fait à chaque phase.

### 6.4 Ce qui diffère

- Centrée sur la chaîne **spec → plan → tâches → code** ; la **revue de code**, la **sécurité** et la **gestion de la dette** y sont peu traitées.
- Pas de modèle d'organisation ni de gouvernance d'équipe.

### 6.5 À emprunter

- La **checklist de qualité des exigences** avant de planifier.
- L'**analyse de cohérence en lecture seule** entre artefacts avant d'implémenter.
- L'étape de **convergence** : comparer le code livré à la spec et lister ce qui manque.

---

## 7. Correspondance concept par concept

| Concept de ce guide | Superpowers / SDD par sous-agents | BMAD | AI-DLC | Spec-Driven Dev. |
|---|---|---|---|---|
| Fichier d'instructions du dépôt (G2), doctrine (G1) | Skills chargés au démarrage | Contexte projet | Fichiers de règles | Constitution |
| Règle du doute (P2, P3) | Brainstorming, questions | Hypothèses signalées | L'IA questionne avant d'agir | Clarifier |
| `story-writer` | — | PO, stories | Inception | Spécifier |
| `brainstorm` | Brainstorming | Analyste, discussion multi-agents | Mob elaboration | — |
| `ticket-triage` + plan validé | Plan écrit | PM / PO | Plan d'unité | Plan + tâches |
| Tranches (TDD) | Tâches de quelques minutes | Stories détaillées | Bolts | Tâches |
| `implementer`, contexte frais (P9) | **Sous-agent neuf par tâche** | Développeur par story | Agents de construction | Implémenter |
| Relecture en deux passes | **Revue spec puis qualité** | Revue de code | Contrôles qualité | Analyser |
| Plancher + matrice (P10) | Checklists de skills | — | Post-conditions | Checklist d'exigences |
| Preuve (P11) | Vérification avant de déclarer « fait » | — | Validations automatiques | — |
| Traçabilité critère → test | — | Critères d'acceptation | Portes de traçabilité | Convergence |
| `review-fix` | Recevoir une revue | — | — | — |
| Boucle finding → plancher (G6) | Écriture de skills | Rétrospective | Compartiment « apprendre » | Mise à jour de la constitution |
| Mandat d'autonomie | Exécution du plan sans arrêt | Construction sans surveillance | Autonomie par incréments | — |

---

## 8. Les pratiques classiques sous-jacentes

| Pratique | Origine | Où elle vit dans ce guide |
|---|---|---|
| **Test-Driven Development**, *Extreme Programming* | Kent Beck (fin des années 1990) | P7, [10](10-tdd-et-implementation-par-tranches.md) |
| **Agilité** : user stories, INVEST, critères d'acceptation | Manifeste agile (2001), Bill Wake (INVEST) | `story-writer`, [11](11-documentation-produite-avec-l-ia.md) |
| **Behaviour-Driven Development**, Gherkin | Dan North | Critères d'acceptation testables |
| **Revue de code par les pairs**, principe des **quatre yeux** | Pratique d'ingénierie et de contrôle interne | [09](09-revue-de-code-assistee.md), approbation humaine |
| **Moindre privilège**, **séparation des tâches** | Sécurité des systèmes d'information | P4, P6, permissions des agents |
| ***Jidoka*** / **andon** : arrêter la ligne au moindre défaut | Système de production Toyota | Règle du doute (P2) |
| **Défense en profondeur** (modèle du « fromage suisse ») | James Reason (1990) | Filets successifs : hook, self-review, revue, CI |
| **DevSecOps**, sécurité au plus tôt (*shift-left*) | Pratiques DevOps | Canon `security-checklist` pour écrire et relire |
| **ADR** (*Architecture Decision Records*) | Michael Nygard (2011) | P12, [modèle d'ADR](modeles/modele-adr.md) |
| **Docs-as-code** | Communauté de la documentation technique | Arborescence documentaire, doctrine versionnée |
| **GitOps** | Pratiques de déploiement déclaratif | G3 |
| **Conventional Commits**, **SemVer** | Spécifications ouvertes | [12](12-conventions-git-et-tracabilite.md), versions de doctrine |
| **Domain-Driven Design**, Clean Architecture, CQRS | Eric Evans, Robert C. Martin, Greg Young | Gabarits de skills d'architecture |
| **Top 10 OWASP pour les applications LLM** (injection de prompt…) | OWASP | P5, [14](14-securite-confidentialite-et-conformite.md) |
| **Cadre de gestion des risques de l'IA** | NIST AI RMF (2023) | Gouvernance, mesure |
| **Context engineering** | Pratique émergente de l'ingénierie des agents | Briefings, contexte frais, skills à la demande |
| **Augmented coding** (développement augmenté, discipliné) | Expression popularisée par Kent Beck | Esprit général du guide |

---

## 9. Ce que ce guide apporte en plus

Ces éléments sont peu présents, voire absents, des méthodologies publiques citées :

| Apport | Pourquoi c'est utile | Où |
|---|---|---|
| **Plancher et matrice de couverture** auditables | Dire ce qui **n'a pas** été vérifié, rendre deux revues comparables | [09](09-revue-de-code-assistee.md) |
| **Origine des défauts** (périmètre / préexistant / externe) et règle de merge associée | Ne pas bloquer une PR pour une dette qu'elle n'a pas créée, sauf en sécurité | [09](09-revue-de-code-assistee.md) |
| **Relecteurs neufs** par dimension, briefing sans conclusion attendue | Neutraliser le biais de confirmation | P9, [09](09-revue-de-code-assistee.md) |
| **Demande de délégation** contrôlée par la session principale | Garder le jugement hors de la conversation, contrôler la forme | [03](03-architecture-de-reference.md) |
| **Lots de correction** proposés par l'agent, tranchés par l'architecte ; `Corrige:` | Suivi finding ↔ commit, revue traitable fil par fil | [09](09-revue-de-code-assistee.md), [12](12-conventions-git-et-tracabilite.md) |
| **Respect de la doctrine du dépôt** (5 familles), divergence code ↔ spec à deux côtés | Moins de faux positifs, specs périmées détectées | P12 |
| **Séparation lecture / action** comme défense contre l'injection | Un ticket piégé ne déclenche rien | P4, P5 |
| **Gouvernance de la doctrine** : dépôt, SemVer, épinglage, évaluations | Même comportement partout, évolutions maîtrisées | [21](21-gouvernance-de-la-doctrine.md) |
| **Feuille de route d'adoption** et modèle de maturité | Déployer en entreprise, pas seulement sur un poste | [20](20-feuille-de-route-d-adoption.md) |
| **Mesure éthique** : tendances d'équipe, jamais d'évaluation individuelle | Adhésion des équipes, indicateurs fiables | [22](22-mesure-et-amelioration-continue.md) |

---

## 10. Ce que nous recommandons d'emprunter

Ces emprunts ne sont pas encore décrits ailleurs dans le guide. Ils sont proposés pour intégration dans votre doctrine, et à consigner dans le [registre de doctrine](modeles/modele-registre-doctrine.md).

| # | Emprunt | Source | Où l'intégrer | Pour | Contre |
|---|---|---|---|---|---|
| E1 | **Coupe-circuit** : nombre maximal de tours de correction (ex. 3 à 5) avant escalade à l'humain | Superpowers, AI-DLC | `implementer`, `review-fix`, `self-review` | Évite les boucles qui consomment sans converger | Un seuil trop bas interrompt des corrections légitimes |
| E2 | **Checklist de qualité des exigences** avant le plan | Spec-Driven Dev. | `story-writer`, `spec-writer`, gate « plan validé » | Les trous de spec sont trouvés avant le code | Une étape de plus |
| E3 | **Analyse de cohérence en lecture seule** entre story, plan et tranches | Spec-Driven Dev. | Avant `implementer` | Détecte une tranche sans critère, un critère sans tranche | Coût en tokens sur les petits tickets |
| E4 | **Convergence** : comparer le code livré aux critères et lister ce qui manque | Spec-Driven Dev. | Fin de `feature-implement` | Rend la traçabilité critère → test vérifiable | Redondant si la traçabilité est déjà stricte |
| E5 | **Trois compartiments** pour écrire un skill : produit / comment vérifier / ce qu'on apprend | AI-DLC | [modèle de skill](modeles/modele-skill.md) | Des skills vérifiables, une boucle d'apprentissage explicite | Réécriture des skills existants |
| E6 | **Journal d'audit** des décisions prises par les agents (questions, réponses, mandats) | AI-DLC | Dépôt ou ticket | Traçabilité en contexte régulé | Volume à gérer |
| E7 | **« Construit » ≠ « terminé »** : seul un humain clôt une story | BMAD | `feature-implement`, ticketing | Renforce P1 sur la clôture | — |
| E8 | **Écriture des skills pilotée par des tests** (scénarios où l'agent échoue sans le skill) | Superpowers | [21](21-gouvernance-de-la-doctrine.md), [22](22-mesure-et-amelioration-continue.md) | Évaluations concrètes avant publication | Demande d'écrire et de maintenir des scénarios |
| E9 | **Discussion multi-agents** sur une décision structurante | BMAD | `brainstorm` | Plusieurs angles confrontés | Risque de consensus artificiel entre modèles semblables |

**Recommandation** : intégrer **E1, E2 et E7 dès le pilote** (coût faible, gain immédiat), puis E4, E5 et E8 au niveau de maturité 3 ou 4 ([20](20-feuille-de-route-d-adoption.md)).

---

## 11. Choisir ou combiner

```mermaid
---
config:
  layout: dagre
---
flowchart TB
    Q1{"Besoin principal ?"}:::decision
    A["Discipline d'un développeur<br/>avec son agent"]:::core
    B["Structurer une équipe produit<br/>de l'idée au code"]:::core
    C["Cycle complet jusqu'à l'exploitation,<br/>autonomie progressive"]:::core
    D["Specs fiables avant le code"]:::core
    E["Dispositif d'entreprise maîtrisé :<br/>revue, sécurité, gouvernance"]:::core

    R1["Subagent-Driven Development"]:::tech
    R2["BMAD Method"]:::tech
    R3["AI-DLC"]:::tech
    R4["Spec-Driven Development"]:::tech
    R5["Ce guide, en empruntant<br/>E1 à E9 aux autres"]:::store

    Q1 --> A --> R1
    Q1 --> B --> R2
    Q1 --> C --> R3
    Q1 --> D --> R4
    Q1 --> E --> R5

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : rouge = question de départ · bleu = besoin · violet = méthodologie publique la plus adaptée · vert = recommandation de ce guide.

Ces approches **se combinent bien**. Une combinaison fréquente et cohérente :

1. **Spec-Driven Development** pour le cadrage : constitution, spec, clarification, checklist d'exigences.
2. **Subagent-Driven Development** pour l'implémentation : un sous-agent neuf par tranche, TDD, revue en deux temps.
3. **Ce guide** pour la revue formelle, la sécurité, la gouvernance de la doctrine et l'adoption.
4. **AI-DLC** comme cadre de réflexion pour la montée en autonomie : conditions d'arrêt, post-conditions vérifiables.

Une règle à respecter : **une seule doctrine de référence**. Si vous combinez, écrivez la combinaison dans votre dépôt de doctrine (G1) plutôt que d'installer plusieurs méthodes côte à côte, qui se contrediraient (ex. deux définitions de « terminé »).

---

## 12. Le contre-modèle : le développement à l'intuition

À l'opposé de toutes ces méthodes se trouve le **développement à l'intuition** (souvent appelé *vibe coding*) : on décrit vaguement ce qu'on veut, on accepte le code généré sans le lire, on corrige en relançant jusqu'à ce que « ça marche ».

| Développement à l'intuition | Méthodes structurées |
|---|---|
| Pas de spec, pas de plan | Spec et plan validés |
| Code accepté sans lecture | Diff relu, revue indépendante |
| Tests absents ou écrits après | Test d'abord |
| L'IA décide en silence | L'IA demande |
| Aucune trace des décisions | Décisions écrites, traçabilité |

Acceptable pour un **prototype jetable et personnel** ; à proscrire pour du code qui sera maintenu, partagé ou mis en production.

---

## 13. Adapter à votre contexte

| Situation | Recommandation |
|---|---|
| **Développeur seul ou très petite équipe** | Partir de Subagent-Driven Development + TDD ; ajouter `self-review` et une revue légère (back/front + sécurité) de ce guide |
| **Équipe produit qui pratique déjà Scrum** | S'inspirer des rôles de BMAD pour le cadrage ; garder le découpage par métier et la revue de ce guide pour la construction |
| **Organisation qui vise l'autonomie progressive** | Utiliser les trois compartiments et les conditions d'arrêt d'AI-DLC ; n'étendre l'autonomie qu'aux étapes dont les post-conditions sont vérifiables par un programme |
| **Secteur régulé** | Ce guide + journal d'audit (E6) + portes de traçabilité automatiques ; spécifications formelles inspirées de SDD |
| **Organisation déjà équipée d'une de ces méthodes** | Ne pas tout remplacer : ajouter les briques manquantes (souvent revue, sécurité, gouvernance) et documenter la combinaison |

**Décision à prendre** : *adopter une méthodologie publique telle quelle, ou construire votre doctrine à partir de ce guide en empruntant ?*

| Option | Pour | Contre |
|---|---|---|
| Adopter telle quelle | Démarrage rapide, communauté, mises à jour | Dépendance à un rythme et à des choix externes ; lacunes à combler quand même |
| Construire sa doctrine à partir de ce guide | Adaptée à vos contraintes, gouvernée en interne | Effort de rédaction et de maintenance |
| **Hybride (recommandé)** | Le meilleur des deux, doctrine unique | Demande un propriétaire de doctrine clairement désigné ([21](21-gouvernance-de-la-doctrine.md)) |

---

## 14. Références

Les liens et contenus ont été consultés en décembre 2026 ; vérifiez la version courante avant de vous y référer.

| Référence | Lien |
|---|---|
| Superpowers — bibliothèque de skills et Subagent-Driven Development | <https://github.com/obra/superpowers> |
| BMAD Method — documentation | <https://docs.bmad-method.org/> |
| BMAD Method — dépôt | <https://github.com/bmad-code-org/BMAD-METHOD> |
| AI-DLC — présentation de la méthodologie | <https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/> |
| AI-DLC — workflows open source | <https://awslabs.github.io/aidlc-workflows/> |
| Spec-Driven Development — kit et documentation | <https://github.github.io/spec-kit/> |
| Spec-Driven Development — philosophie | <https://github.com/github/spec-kit/blob/main/spec-driven.md> |
| Spécification ouverte des skills d'agents | <https://agentskills.io/specification> |
| OWASP Top 10 pour les applications LLM | <https://owasp.org/www-project-top-10-for-large-language-model-applications/> |
| NIST AI Risk Management Framework | <https://www.nist.gov/itl/ai-risk-management-framework> |
| Architecture Decision Records | <https://adr.github.io/> |
| Conventional Commits | <https://www.conventionalcommits.org/> |
| Semantic Versioning | <https://semver.org/> |
| Model Context Protocol | <https://modelcontextprotocol.io/> |

---

## 15. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) : les principes P1 à P15 cités dans les comparaisons.
- [03 — Architecture de référence](03-architecture-de-reference.md) : délégation, doctrine, permissions.
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) : le principal apport propre du guide.
- [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md) : le cœur commun avec Subagent-Driven Development.
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md) : à quel niveau de maturité intégrer chaque emprunt.
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md) : consigner une combinaison de méthodes.
- [23 — Choisir son outillage](23-choisir-son-outillage.md) : la méthode d'abord, l'outil ensuite.

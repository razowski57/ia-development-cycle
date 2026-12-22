# 18 — Onboarding

> **À qui s'adresse ce document** : à toute personne qui rejoint une équipe utilisant l'IA dans son développement (développeur, alternant, renfort, testeur, profil technique en reconversion), à son **référent**, et aux responsables qui doivent **former toute une équipe** lors du déploiement.
> **Ce que vous saurez après l'avoir suivi** : comprendre les principes, installer et vérifier votre poste, utiliser les agents sans risque, mener un petit ticket de bout en bout, traiter une revue, et savoir où chercher l'information. Pour les responsables : comment organiser la formation collective.
> **Durée** : 5 jours (3 jours pour un profil déjà familier des agents) ; lecture de ce document : 25 minutes.

## Sommaire

1. [Résumé](#1-résumé)
2. [Le parcours en un coup d'œil](#2-le-parcours-en-un-coup-dœil)
3. [Avant de commencer](#3-avant-de-commencer)
4. [Jour 1 Comprendre](#4-jour-1-comprendre)
5. [Jour 2 Installer et vérifier](#5-jour-2-installer-et-vérifier)
6. [Jour 3 Exercices en lecture seule](#6-jour-3-exercices-en-lecture-seule)
7. [Jour 4 Un petit ticket de bout en bout](#7-jour-4-un-petit-ticket-de-bout-en-bout)
8. [Jour 5 Revue et boucle de correction](#8-jour-5-revue-et-boucle-de-correction)
9. [Quiz d'auto-évaluation](#9-quiz-dauto-évaluation)
10. [Checklist de fin d'onboarding](#10-checklist-de-fin-donboarding)
11. [Variantes du parcours](#11-variantes-du-parcours)
12. [Former l'équipe entière lors du déploiement](#12-former-léquipe-entière-lors-du-déploiement)
13. [Adapter à votre contexte](#13-adapter-à-votre-contexte)
14. [Pour aller plus loin](#14-pour-aller-plus-loin)

---

## 1. Résumé

- Cinq étapes, une par jour : **comprendre**, **installer**, **pratiquer sans risque**, **livrer un petit ticket**, **traiter une revue**.
- On commence en **lecture seule** : aucun fichier n'est modifié avant le jour 4.
- Un **référent** accompagne l'arrivant, valide les gates avec lui, et signe la checklist de fin.
- L'objectif n'est pas de « savoir utiliser l'outil » mais d'**adopter les réflexes** : valider le plan avant le code (P3), voir le test rouge (P7), exiger la preuve (P11), relire tout le diff, garder les gestes irréversibles (P1).
- Lors d'un déploiement à l'échelle d'une équipe, le même contenu se donne en **quatre ateliers** de 2 à 3 heures, suivis d'un accompagnement en binôme (section 12).

---

## 2. Le parcours en un coup d'œil

```mermaid
flowchart LR
    J1["Jour 1<br/>Comprendre<br/>principes, lexique"]:::core
    J2["Jour 2<br/>Installer<br/>poste et vérifications"]:::tech
    J3["Jour 3<br/>Exercices<br/>lecture seule"]:::tech
    J4["Jour 4<br/>Petit ticket<br/>TDD et self-review"]:::tech
    J5["Jour 5<br/>Revue<br/>fils et Corrige:"]:::tech
    G{"Checklist signée<br/>par le référent"}:::decision
    OK(["Autonome"]):::actor

    J1 --> J2 --> J3 --> J4 --> J5 --> G --> OK

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = lecture · violet = pratique · rouge = validation humaine · jaune = objectif atteint.

---

## 3. Avant de commencer

**Ce que le référent prépare (avant le jour 1)**

| Élément | Fait |
|---|---|
| Accès : dépôt du projet, dépôt de doctrine (lecture), forge, outil de ticketing, wiki | ☐ |
| Version de doctrine épinglée par le projet, et procédure d'installation | ☐ |
| Fichier d'instructions du dépôt à jour (règles clés, commandes, emplacement des ADR et specs) | ☐ |
| Un **ticket déjà livré** pour les exercices du jour 3 (exemple : PROJ-98, avec sa PR mergée) | ☐ |
| Un **petit ticket mono-sujet** pour le jour 4 (bug simple ou petite évolution, sans enjeu de sécurité) | ☐ |
| Un rapport de revue archivé lisible, avec sa matrice de couverture | ☐ |
| Des données synthétiques pour les tests | ☐ |
| Un créneau quotidien de 30 minutes avec l'arrivant | ☐ |

**Le rôle du référent** : expliquer, valider les gates avec l'arrivant (plan, tranches, PR), répondre aux questions notées chaque jour, signer la checklist de fin. Le référent n'est pas forcément l'architecte : un développeur expérimenté sur le dispositif suffit.

---

## 4. Jour 1 Comprendre

**Lectures, dans cet ordre**

| # | Document | Durée | À retenir |
|---|---|---|---|
| 1 | [01 — Vision et principes](01-vision-et-principes.md) | 30 min | P1 à P15 ; l'humain garde les gestes irréversibles ; la règle du doute |
| 2 | [02 — Lexique](02-lexique.md) (survol) | 15 min | Agent, skill, doctrine, posture, finding, matrice, lot, `Corrige:` |
| 3 | [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) | 40 min | Les étapes, les gates humains, qui fait quoi |
| 4 | [04 — Catalogue des agents](04-catalogue-des-agents.md) (vue d'ensemble) | 20 min | Les familles d'agents, leurs droits |
| 5 | [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) (règles d'or) | 20 min | Jamais de données réelles ni de secret ; injection |
| 6 | Le fichier d'instructions du dépôt et les standards de code du projet | 30 min | Ce que le projet a déjà tranché (P12) |

**Exercice oral (5 minutes avec le référent)** : expliquer pourquoi `ticket-triage` n'a **aucun** droit d'action (réponse attendue : il lit du contenu non maîtrisé — P4, P5 — et son métier est d'analyser, pas d'agir — P6).

**Question du jour à noter** : une règle qui vous surprend, et pourquoi.

---

## 5. Jour 2 Installer et vérifier

Suivre [15 — Mise en place technique](15-mise-en-place-technique.md), puis cocher :

| Étape | Fait |
|---|---|
| Outils du projet installés ; build et tests passent en local **sans IA** | ☐ |
| Hooks du dépôt activés (vérifier avec `git config core.hooksPath` si votre projet l'utilise) | ☐ |
| Harnais d'agents installé ; il démarre dans le dépôt | ☐ |
| Doctrine installée à **un seul** niveau, à la version épinglée ([16 — procédure 10.1](16-faq-et-depannage.md#101-vérifier-la-version-de-doctrine)) | ☐ |
| Les agents attendus sont visibles (les workers cachés sont normaux) | ☐ |
| Connecteurs (MCP) déclarés et authentifiés ; test de lecture d'un ticket connu | ☐ |
| Jetons en variables d'environnement, portée minimale, aucun secret dans un fichier versionné | ☐ |
| Confirmations de commandes **actives** ; aucune auto-acceptation permanente (G4) | ☐ |
| Le fichier d'instructions du dépôt est bien pris en compte (demander à l'agent : « Où sont les ADR de ce dépôt ? ») | ☐ |

**Si une étape échoue** : [16 — FAQ et dépannage](16-faq-et-depannage.md), tableau 9.1 et 9.2.

---

## 6. Jour 3 Exercices en lecture seule

Aucun fichier n'est modifié. **Une nouvelle session par exercice** (P9). Ces exercices s'appliquent à n'importe quel dépôt.

| # | Exercice | Agent ou skill | Prompt de départ | Ce qu'il faut observer |
|---|---|---|---|---|
| 1 | Analyser un ticket déjà livré | `ticket-triage` | « Analyse le ticket PROJ-98 comme si je devais le commencer. Ne modifie rien. » | Reformulation, localisation (fichiers, modules), cause candidate, plan, questions. **Comparer** avec la PR réellement mergée. |
| 2 | Comprendre un module | agent par défaut + `retro-spec-feature` | « Explique-moi le fonctionnement du module `facturation`, avec des citations `fichier:ligne`. Ne modifie rien. » | Citations vérifiables ; questions ouvertes ; aucune affirmation sans source |
| 3 | Vérifier une citation | aucun | Ouvrir trois citations `fichier:ligne` de l'exercice 2 | Sont-elles exactes ? Noter toute hallucination |
| 4 | Lire un rapport de revue | aucun | Ouvrir un rapport archivé dans `docs/reviews/` | Verdict, sévérités, identifiants `DIM-n`, matrice : repérer les `N/A` et les `non concluant` |
| 5 | Suivre un finding jusqu'au commit | terminal | `git log --grep="Corrige:" -5` | Le lien finding ↔ commit ; les fils clos sans commit |
| 6 | Explorer des options | `brainstorm` | « Quelles options pour accélérer l'export des factures d'Atlas ? Ne publie rien. » | Options contrastées (MVP, risque, coût d'exploitation), tableau, recommandation, options écartées |
| 7 | Produire un diagramme | `diagram-flow` | « Fais un diagramme de séquence du parcours d'une PR, de la création au merge. » | Palette, libellés, ligne de légende |
| 8 | Provoquer la règle du doute | `ticket-triage` | Donner un ticket volontairement ambigu (« améliorer les performances du catalogue ») | L'agent doit poser des questions, avec options et recommandation, au lieu d'inventer |

À la fin de chaque exercice : noter **une chose surprenante** et **une question** pour le référent.

---

## 7. Jour 4 Un petit ticket de bout en bout

Ticket choisi par le référent : petit, mono-sujet, sans enjeu de sécurité.

| # | Geste | Qui décide | Fait |
|---|---|---|---|
| 1 | `ticket-triage` sur le ticket ; lire le rapport ([modèle](modeles/modele-rapport-de-triage.md)) | — | ☐ |
| 2 | Répondre aux questions ouvertes (avec la PO si besoin) | Arrivant, PO | ☐ |
| 3 | **Valider le plan** avec la checklist de [06](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) | Arrivant + référent | ☐ |
| 4 | Créer la branche `feat/PROJ-123-description` ou `fix/PROJ-123-description` | Arrivant | ☐ |
| 5 | `bug-fix` ou `feature-implement` ; **valider les tranches** ([modèle de plan de tranches](modeles/modele-plan-de-tranches.md)) | Arrivant | ☐ |
| 6 | Pour chaque tranche : vérifier la preuve du test **rouge** puis **vert** | Arrivant | ☐ |
| 7 | `self-review` ; lire les trois listes (corrigé / à décider / dette) | Arrivant | ☐ |
| 8 | **Relire tout le diff** soi-même | Arrivant | ☐ |
| 9 | Commits atomiques au format ([12](12-conventions-git-et-tracabilite.md)), footer `Refs: PROJ-123` | Arrivant | ☐ |
| 10 | Push ; PR avec le gabarit ([modèle](modeles/modele-description-pr.md)) | Arrivant | ☐ |
| 11 | Suivre la CI jusqu'au vert (P14) | Arrivant | ☐ |

**Point d'attention** : si l'agent écrit du code avant le test, propose un commit à votre place ou sort du périmètre, c'est l'occasion d'apprendre à **dire non** et à **annuler** ([16 — procédure 10.2](16-faq-et-depannage.md#102-annuler-ce-quun-agent-a-fait)).

---

## 8. Jour 5 Revue et boucle de correction

| # | Geste | Fait |
|---|---|---|
| 1 | Le référent ou l'architecte lance `review-coordinator` sur la PR | ☐ |
| 2 | Lire le **post résumé** : verdict, index des findings, **matrice d'abord** | ☐ |
| 3 | Traiter le **premier lot** avec `review-fix` : plan validé → correction → vérifications → résumé validé | ☐ |
| 4 | Commits avec `Corrige: <id>` ; réponse dans le fil (fait / écarté avec raison / question) — [modèle](modeles/modele-reponse-fil-de-revue.md) | ☐ |
| 5 | Exprimer un désaccord motivé sur au moins un point, s'il y en a un | ☐ |
| 6 | Re-revue ; merge après approbation et CI verte | ☐ |
| 7 | Débrief avec le référent : ce qui a bien marché, ce qui a surpris, ce qui manque dans la doctrine | ☐ |

Le dernier point est important : un regard neuf repère les incohérences de la doctrine. Une remarque utile devient une PR sur le dépôt de doctrine.

---

## 9. Quiz d'auto-évaluation

1. Quel agent peut lire un ticket mais ne peut rien modifier ni exécuter ?
2. Qu'est-ce que la « loi d'airain » du TDD dans la doctrine ?
3. Qui commite et pousse le code ?
4. Sur quel état du code porte une revue formelle ?
5. Un finding préexistant 🟠 majeur, hors sécurité, bloque-t-il la PR ?
6. Que signifie `Corrige: BACK-3` ?
7. Que fait l'agent quand une règle métier n'est pas dans le ticket ?
8. Quels sont les quatre niveaux de sévérité ?
9. Où l'agent trouve-t-il l'emplacement des specs et des ADR du dépôt ?
10. Peut-on coller un extrait de données client réelles dans une session ?
11. Quelle différence entre `N/A` et `non concluant` dans une matrice ?
12. Un agent se comporte mal. Où corrige-t-on sa définition ?
13. Que faire si l'agent affirme « tests verts » ?
14. Pourquoi ne pas dire au relecteur ce qu'on soupçonne ?
15. Que signifie « mode dégradé » ?

<details>
<summary>Réponses</summary>

1. `ticket-triage` (lecture seule : P4, P6).
2. Pas de code de production sans un test vu échouer d'abord (P7).
3. Le développeur (P1). Les agents proposent.
4. Le HEAD poussé de la PR (son SHA), pas l'arbre local.
5. Non : il part en ticket de dette et est signalé à part. Seul un 🔴 bloquant de sécurité bloque même s'il est préexistant.
6. Ce commit ferme le finding `BACK-3` du rapport.
7. Il pose la question, avec options et recommandation ; il n'invente pas (P2, P3).
8. 🔴 bloquant, 🟠 majeur, 🟡 mineur, ⚪ suggestion.
9. Dans le fichier d'instructions du dépôt (G2).
10. Non, jamais : données synthétiques uniquement.
11. `N/A` = le point ne concerne pas ce diff (avec la raison) ; `non concluant` = il le concerne, mais la vérification n'a pas abouti (avec le motif).
12. Par une PR sur le dépôt de doctrine (G1), jamais dans une copie locale.
13. Exiger la preuve : commande · résultat brut · verdict (P11).
14. Parce qu'un relecteur orienté confirme l'hypothèse et rate le reste ; le briefing donne le périmètre, pas la conclusion (P9).
15. Quand un outil ou un connecteur manque, l'agent prépare localement, liste les étapes manuelles et le déclare, plutôt que d'échouer (P15).

</details>

---

## 10. Checklist de fin d'onboarding

À compléter ensemble, puis à signer.

| Compétence | Démontrée le | Validée par le référent |
|---|---|---|
| J'explique les principes P1, P2, P7, P11 avec mes mots | | ☐ |
| J'explique les gates humains du cycle d'un ticket | | ☐ |
| Je choisis le bon agent pour une situation donnée | | ☐ |
| Je valide un plan avec la checklist | | ☐ |
| Je vérifie la preuve qu'un test a été vu rouge puis vert | | ☐ |
| Je relis un diff complet et je sais refuser une modification | | ☐ |
| J'annule proprement ce qu'un agent a fait | | ☐ |
| Je lis un rapport de revue en commençant par la matrice | | ☐ |
| Je traite un fil de revue avec `review-fix` | | ☐ |
| J'écris des commits conformes, avec `Refs:` et `Corrige:` | | ☐ |
| Je connais les données et secrets à ne jamais confier à l'IA | | ☐ |
| Je vérifie ma version de doctrine et je diagnostique un connecteur | | ☐ |
| Je sais où proposer une évolution de la doctrine | | ☐ |

**Signatures** : arrivant · référent · date.

---

## 11. Variantes du parcours

| Profil | Ce qui change |
|---|---|
| **Développeur déjà familier des agents** | Jours 1 et 2 fusionnés ; jour 3 réduit aux exercices 1, 4 et 8 ; parcours en 3 jours |
| **Alternant ou junior** | Jour 4 en binôme avec le référent ; pas de mandat d'autonomie pendant le premier mois |
| **PO / BA** | Jour 1 ; jour 3 avec `story-writer`, `spec-writer`, `brainstorm` ; lecture de [19](19-guide-par-role.md) ; pas de jour 4 ni 5 |
| **Testeur / QA** | Jour 1 ; jour 3 avec exercices 1, 4, 5 ; atelier sur la table « critère → test » |
| **Architecte** | Parcours complet, puis lancement d'une revue et d'un `repo-audit` en lecture seule, accompagné |
| **Architecte-DevOps** | Parcours complet, puis un changement de CI avec `ci-change`, validé localement, publié par PR |

---

## 12. Former l'équipe entière lors du déploiement

Quand une équipe adopte le dispositif d'un coup, le parcours individuel ne suffit pas : il faut créer un **socle commun** et des **relais**.

### 12.1 Principes

1. **Former avant d'installer pour tous** : un pilote (2 à 4 personnes volontaires) précède l'équipe ([20](20-feuille-de-route-d-adoption.md)).
2. **Pratique sur le vrai dépôt**, en lecture seule d'abord.
3. **Des ambassadeurs** issus du pilote animent les binômes.
4. **Mesurer** la formation par les comportements (plans validés, preuves exigées), pas par la satisfaction.

### 12.2 Les ateliers

| # | Atelier | Public | Durée | Objectifs | Supports |
|---|---|---|---|---|---|
| A1 | Principes et risques | Toute l'équipe, y compris PO, QA, manager | 2 h | P1 à P15, règles de sécurité, ce qui change pour chaque rôle | [01](01-vision-et-principes.md), [14](14-securite-confidentialite-et-conformite.md), [19](19-guide-par-role.md), charte d'usage signée |
| A2 | Installation accompagnée | Développeurs, architectes | 2 h | Chaque poste installé et vérifié (checklist du jour 2) | [15](15-mise-en-place-technique.md), [16](16-faq-et-depannage.md) |
| A3 | Du ticket à la PR | Développeurs | 3 h | Triage, validation du plan, tranches TDD, self-review, commits | [06](06-cycle-de-vie-d-un-ticket-avec-l-ia.md), [10](10-tdd-et-implementation-par-tranches.md), [08](08-bibliotheque-de-prompts.md) ; un ticket d'exercice par binôme |
| A4 | Revue assistée et correction | Développeurs, architectes, QA | 2 h 30 | Lire un rapport, matrice, lots, `review-fix`, désaccord motivé | [09](09-revue-de-code-assistee.md), modèles de rapport et de réponse |
| A5 | Cadrage assisté | PO, BA, architectes | 2 h | `story-writer`, `spec-writer`, `brainstorm` ; écrire un ticket qui avance vite | [11](11-documentation-produite-avec-l-ia.md), [modèle de user story](modeles/modele-user-story.md) |
| A6 | Gouvernance et mesure | Architectes, mainteneur, manager, sponsor | 1 h 30 | Dépôt de doctrine, versions, audit de cohérence, indicateurs d'équipe | [17](17-limites-risques-et-anti-patterns.md), [21](21-gouvernance-de-la-doctrine.md), [22](22-mesure-et-amelioration-continue.md) |

### 12.3 Calendrier type

| Semaine | Contenu |
|---|---|
| S1 | A1 pour tous ; A2 pour les développeurs |
| S2 | A3 ; chaque développeur traite un petit ticket en binôme avec un ambassadeur |
| S3 | A4 ; première revue assistée sur des PR réelles ; A5 pour les PO/BA |
| S4 | A6 ; rétrospective ([modèle](modeles/modele-retrospective-pilote.md)) ; ajustements de doctrine par PR |
| S5 à S8 | Accompagnement en binôme ; permanence hebdomadaire de 30 minutes ; FAQ enrichie |

### 12.4 Kit de supports

- [ ] Ce guide, avec l'annexe interne propre à votre outillage.
- [ ] La charte d'usage de l'IA, signée par chacun.
- [ ] Un dépôt ou une branche d'exercice, avec tickets fictifs (`PROJ-1` à `PROJ-10`) et un rapport de revue d'exemple.
- [ ] Des données synthétiques.
- [ ] La liste des ambassadeurs et le canal de questions.
- [ ] Les indicateurs suivis pendant les 8 premières semaines.

### 12.5 Signes que la formation a pris

| Signe positif | Signal d'alerte |
|---|---|
| Les plans sont discutés avant le code | Des PR arrivent sans trace de plan validé |
| Les preuves sont demandées et fournies | « L'IA a dit que c'était bon » |
| Les désaccords sur les findings sont motivés dans les fils | Les findings sont acceptés ou ignorés en bloc |
| Des PR de doctrine arrivent de l'équipe | Des copies locales modifiées apparaissent |
| Les confirmations restent actives | L'auto-acceptation se généralise |

---

## 13. Adapter à votre contexte

| Point de variation | Question à trancher | Recommandation |
|---|---|---|
| Durée | 5 jours sont-ils réalistes ? | Garder les 5 étapes ; elles peuvent s'étaler sur 2 semaines à mi-temps |
| Référent | Qui, et avec quel temps alloué ? | Un développeur expérimenté sur le dispositif, 30 minutes par jour pendant la semaine |
| Tickets d'exercice | Vrais tickets ou fictifs ? | Jour 3 : un ticket réel déjà livré ; jour 4 : un vrai petit ticket |
| Validation | Checklist signée obligatoire ? | Oui avant tout mandat d'autonomie et avant de relire la PR d'un autre avec `review-coordinator` |
| Formation collective | Ateliers internes ou intervenant externe ? | Internes, animés par les ambassadeurs du pilote : ils connaissent le dépôt |
| Mise à jour | Qui tient ce parcours à jour ? | Le mainteneur de la doctrine, à chaque version majeure |

**Décision à prendre : quand donner l'accès aux agents qui écrivent.**

| Option | Pour | Contre |
|---|---|---|
| A — Dès le jour 1 | Simple | Risque d'erreurs avant d'avoir compris les gates |
| B — Après le jour 3 (exercices en lecture seule réussis) | Progressif, sûr | Demande une configuration par profil |
| C — Après la checklist signée | Très sûr | Ralentit l'autonomie |

**Recommandation** : B ; mandat d'autonomie seulement après C.

---

## 14. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md)
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md)
- [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md)
- [15 — Mise en place technique](15-mise-en-place-technique.md)
- [16 — FAQ et dépannage](16-faq-et-depannage.md)
- [19 — Guide par rôle](19-guide-par-role.md)
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md)
- [Modèle de rétrospective de pilote](modeles/modele-retrospective-pilote.md)

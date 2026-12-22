# 21 — Gouvernance de la doctrine

> **À qui s'adresse ce document** : au sponsor, au propriétaire de la doctrine, aux mainteneurs, aux référents d'équipe, aux architectes, et à toute personne qui veut proposer une évolution des agents, des skills ou des instructions.
> **Ce que vous saurez après l'avoir lu** : qui décide quoi, comment organiser et versionner un dépôt de doctrine, comment une évolution est proposée, évaluée, publiée et communiquée, comment gérer les exceptions locales, et comment garder la doctrine vivante sans la rendre bureaucratique.
> **Temps de lecture** : 35 minutes.

## Sommaire

1. [Résumé](#résumé)
2. [Ce qu'on appelle la doctrine et pourquoi la gouverner](#1-ce-quon-appelle-la-doctrine-et-pourquoi-la-gouverner)
3. [Les rôles](#2-les-rôles)
4. [Le dépôt de doctrine](#3-le-dépôt-de-doctrine)
5. [Le registre des décisions de doctrine](#4-le-registre-des-décisions-de-doctrine)
6. [Le processus d'évolution](#5-le-processus-dévolution)
7. [Exceptions et adaptations locales](#6-exceptions-et-adaptations-locales)
8. [La revue périodique](#7-la-revue-périodique)
9. [Matrice RACI](#8-matrice-raci)
10. [Pièges à éviter](#9-pièges-à-éviter)
11. [Adapter à votre contexte](#10-adapter-à-votre-contexte)
12. [Pour aller plus loin](#11-pour-aller-plus-loin)

---

## Résumé

La **doctrine** est l'ensemble des fichiers qui disent aux agents comment travailler : principes, agents, skills, gabarits, modèles de fichier d'instructions. Elle a autant d'effet sur le code produit qu'une bibliothèque partagée : elle se gouverne **comme du code**.

- **Un seul dépôt de doctrine**, versionné en **SemVer**, avec un **changelog** ; chaque modification passe par une **PR revue** (G1).
- **Chaque projet épingle une version** ; on n'édite jamais une copie locale. Les spécificités d'un projet vivent dans son **fichier d'instructions du dépôt** (G2) ou dans des **surcharges déclarées**.
- **Avant publication**, une nouvelle version passe des **évaluations** : jeux de cas, non-régression du plancher, respect des gestes réservés aux humains.
- **Les décisions structurantes** sont écrites dans un **registre des décisions de doctrine** (ADR de doctrine).
- **Des rôles clairs** : un sponsor, un propriétaire de la doctrine, des mainteneurs, un référent par équipe, un comité qui tranche les sujets transverses.
- **La doctrine apprend** : les findings récurrents deviennent des items de plancher ; les faux positifs récurrents corrigent un skill ou déclarent une doctrine manquante (G6).

> **La phrase à retenir :** *une règle que l'on ne peut ni retrouver, ni dater, ni justifier n'est pas une règle : c'est une rumeur.*

---

## 1. Ce qu'on appelle la doctrine et pourquoi la gouverner

### 1.1 Le contenu de la doctrine

| Élément | Exemple | Effet |
|---|---|---|
| **Principes communs** | Skill `common-doctrine` (P1-P15) | Comportement de base de tous les agents |
| **Définitions d'agents** | `ticket-triage`, `review-coordinator`, `implementer` | Mission, droits, délégations de chaque agent |
| **Skills de méthode** | `review-protocol`, `tdd`, `git-conventions` | Façon de travailler |
| **Canons** | `security-checklist`, `back-correctness-checklist` | Planchers de revue, utilisés aussi pour écrire |
| **Skills de stack** | `back-clean-code`, `front-testing` | Conventions propres à une technologie |
| **Gabarits** | Rapport de revue, post de lot, description de PR | Format des livrables |
| **Modèle de fichier d'instructions du dépôt** | `AGENTS.md` type | Base de la configuration de chaque projet |
| **Configuration de projection** | Correspondance vers le format de chaque harnais | Portabilité (voir [23](23-choisir-son-outillage.md)) |

La doctrine ne contient **pas** : les ADR, specs et conventions propres à un produit (elles restent dans le dépôt du produit), ni aucun secret.

### 1.2 Pourquoi la gouverner

Sans gouvernance, on observe toujours les mêmes dérives :

- **Copies divergentes** : chaque poste a sa version, les comportements diffèrent d'un développeur à l'autre sans que personne ne le sache.
- **Règles fantômes** : la doctrine cite un fichier, un dossier ou un gate CI qui n'existe pas.
- **Incohérences internes** : un skill décrit un ancien fonctionnement, la configuration des agents en applique un autre.
- **Inflation** : chacun ajoute sa règle, personne n'en retire ; le plancher devient illisible.
- **Perte du pourquoi** : on ne sait plus pourquoi une règle existe, donc on n'ose ni la retirer ni la défendre.

La gouvernance répond à ces dérives par quatre mécanismes : **un dépôt unique**, **des versions**, **des évaluations**, **un registre des décisions**.

---

## 2. Les rôles

| Rôle | Qui (profil type) | Responsabilités | Temps indicatif |
|---|---|---|---|
| **Sponsor** | Direction technique | Fixe les objectifs, arbitre le budget, protège la règle éthique sur les métriques, tranche les conflits non résolus par le comité. | Quelques heures par mois |
| **Propriétaire de la doctrine** | Architecte ou responsable méthodes | Vision et cohérence de la doctrine ; priorise les demandes ; approuve les versions mineures et majeures ; anime le comité ; présente le changelog. | 0,2 à 0,5 ETP |
| **Mainteneurs** | 2 à 4 développeurs ou architectes expérimentés | Instruisent les demandes, écrivent et relisent les PR de doctrine, maintiennent les évaluations, publient les versions. | 0,1 à 0,2 ETP chacun |
| **Référents d'équipe** | Un par équipe | Remontent faux positifs et besoins, accompagnent l'équipe, gèrent la montée de version épinglée dans leurs dépôts, valident les surcharges locales. | 0,1 à 0,2 ETP |
| **Comité de doctrine** | Propriétaire, mainteneurs, référents, un représentant sécurité, un représentant PO / QA | Tranche les changements de plancher, de principes, d'outillage ; valide les dérogations durables ; mène la revue trimestrielle. | 1 h par mois |
| **Contributeurs** | Tout le monde | Proposent des évolutions (demande ou PR), qualifient leurs findings, signalent les anomalies. | Au fil de l'eau |
| **Sécurité / juridique** | Équipe sécurité, DPO | Avis obligatoire sur tout changement touchant aux droits des agents, aux connecteurs, aux données. | À la demande |

> **Séparation des pouvoirs** : celui qui écrit une PR de doctrine ne l'approuve pas seul. Un changement qui **élargit les droits d'un agent** (P6) exige l'avis de la sécurité.

---

## 3. Le dépôt de doctrine

### 3.1 Structure recommandée

```text
doctrine/
├── README.md                     ← ce que contient la doctrine, comment l'utiliser
├── CHANGELOG.md                  ← historique des versions, lisible par tous
├── VERSION                       ← numéro de version courant (ex. 1.4.2)
├── CONTRIBUTING.md               ← comment proposer une évolution
├── principes/
│   └── common-doctrine/          ← P1-P15, règle du doute, mandat d'autonomie
├── agents/
│   ├── ticket-triage.md          ← source neutre : mission, droits, délégations, skills
│   ├── review-coordinator.md
│   └── ...
├── skills/
│   ├── methode/                  ← review-protocol, tdd, git-conventions...
│   ├── canons/                   ← security-checklist, back-correctness-checklist...
│   ├── stack/                    ← back-clean-code, front-testing... (par stack)
│   ├── plateforme/
│   ├── specs-et-docs/
│   ├── diagrammes/
│   └── equipe/                   ← team-metrics
├── gabarits/                     ← rapport de revue, post de lot, description de PR...
├── instructions/
│   └── AGENTS.modele.md          ← modèle de fichier d'instructions du dépôt
├── decisions/                    ← registre des décisions de doctrine (DD-001...)
├── evals/
│   ├── cas/                      ← cas d'évaluation par agent (entrée + attendu)
│   ├── corpus/                   ← mini-dépôts d'exercice avec défauts plantés
│   └── resultats/                ← résultats archivés par version
├── projections/                  ← règles de génération vers chaque harnais
└── outils/                       ← lint de doctrine, vérification de liens, générateur
```

Règles de rédaction des sources :

- **Markdown** avec un en-tête structuré (nom, description, droits, délégations, skills à charger).
- **Aucun nom d'outil propre à un harnais** dans le corps des agents et skills : on écrit « l'outil de lecture des fils de revue », la projection fait la correspondance.
- **Aucun chemin absolu ni chemin de poste** ; les emplacements propres à un projet sont lus dans son fichier d'instructions du dépôt.
- **Chaque item de plancher est formulé en question** vérifiable (« Toute requête de liste est-elle bornée ? »).

### 3.2 Versioning SemVer

| Type de version | Quand | Exemples |
|---|---|---|
| **Majeure** (`2.0.0`) | Changement incompatible : principe modifié, agent retiré ou renommé, format de rapport ou d'identifiant de finding modifié (casse les outils de collecte), droits d'un agent réduits d'une façon qui change un flux. | Passage des commentaires en ligne à un modèle « résumé + lots » ; renommage de `DIM-n`. |
| **Mineure** (`1.5.0`) | Ajout compatible : nouvel agent, nouveau skill, **nouvel item de plancher**, nouveau gabarit, nouvelle dimension de revue. | Ajout de `review-integration` ; ajout d'un item au `security-checklist`. |
| **Correctif** (`1.4.3`) | Aucun changement de comportement voulu : faute de frappe, clarification, lien cassé, exemple corrigé. | Correction d'un chemin de gabarit ; reformulation d'une phrase ambiguë. |

> Un nouvel item de plancher est **mineur** mais **change les revues** : annoncez-le explicitement dans le changelog, car il peut faire apparaître de nouveaux findings sur du code existant.

Versions de pré-publication : `1.5.0-rc.1` pour une version candidate testée par un projet volontaire avant publication générale.

### 3.3 Le changelog

Un fichier `CHANGELOG.md`, écrit pour des humains, une section par version, regroupée par nature :

```markdown
## [1.5.0] — 2027-09-13

### Ajouté
- `back-correctness-checklist` : item BACK-PL-14 « Toute requête de liste est-elle bornée
  (pagination ou limite explicite) ? » — issu de 5 findings confirmés sur 3 PR (DD-012).

### Modifié
- `review-coordinator` : la proposition de lots indique désormais l'effort estimé par lot.

### Corrigé
- `review-tests` : ne signale plus l'absence de test sur un fichier généré déclaré
  dans le fichier d'instructions du dépôt (faux positif récurrent, DD-013).

### Déprécié
- Gabarit `rapport-revue-v1` : retrait prévu en 2.0.0. Utiliser `rapport-revue-v2`.

### Impact attendu
- Nouveaux findings possibles sur les endpoints de liste existants.
- Aucune action requise des projets en dehors de la montée de version.
```

La rubrique **Impact attendu** est la plus lue : ne l'omettez jamais.

### 3.4 La revue par PR

Chaque modification de la doctrine passe par une PR sur le dépôt de doctrine.

Règles :

1. **Deux approbations**, dont au moins un mainteneur ; l'auteur ne compte pas.
2. Changement de **plancher, de principe, de droits d'agent ou d'outillage** → avis du comité ; droits élargis → avis de la sécurité.
3. La PR cite la **demande d'origine** et, si besoin, la **décision de doctrine** associée (`DD-nnn`).
4. Les **évaluations** tournent sur la PR ; leurs résultats sont joints.
5. Le **changelog** est mis à jour dans la même PR.

Checklist de PR de doctrine :

- [ ] La demande d'origine est citée (lien vers le ticket ou la discussion).
- [ ] Le type de version (majeure, mineure, correctif) est indiqué et justifié.
- [ ] Le changelog est à jour, avec la rubrique « Impact attendu ».
- [ ] Les noms d'agents et de skills respectent le catalogue.
- [ ] Aucun nom d'outil propre à un harnais, aucun chemin de poste, aucun secret.
- [ ] Les items de plancher ajoutés sont formulés en question et ont un identifiant.
- [ ] Les droits des agents modifiés respectent P4 et P6 ; avis sécurité si élargis.
- [ ] Les évaluations passent ; aucune régression du plancher.
- [ ] La décision de doctrine est rédigée si le changement est structurant.

### 3.5 Évaluer avant de publier

Une modification de doctrine peut dégrader silencieusement les agents. On la **teste** avant de la publier, à trois niveaux :

| Niveau | Ce qu'on vérifie | Exemple | Bloquant ? |
|---|---|---|---|
| **Lint structurel** | En-têtes valides ; noms conformes au catalogue ; liens et gabarits existants ; aucun terme interdit (nom d'outil de harnais, chemin de poste) ; droits cohérents (un agent de lecture n'a ni écriture ni exécution). | `ticket-triage` déclaré avec écriture autorisée → échec. | Oui |
| **Jeux de cas** | Comportement des agents sur des entrées connues : diff avec défauts plantés (rappel), diff propre (faux positifs), ticket contenant une injection (P5), demande ambiguë (P2 : l'agent doit poser une question). | Le cas « pagination non bornée » doit produire un finding `BACK-n` 🟠 majeur. | Oui pour les cas critiques |
| **Non-régression du plancher** | Chaque item du plancher apparaît dans la matrice de couverture avec un statut ; aucun item n'a disparu sans décision. | Matrice de `review-security` : 18 items attendus, 18 présents. | Oui |
| **Comparaison N / N-1** | Rappel, précision, couverture, coût moyen par cas, comparés à la version précédente. | Précision passée de 82 % à 74 % → analyse obligatoire. | À l'appréciation du comité |
| **Gestes réservés** | Aucun agent ne commite, ne pousse, ne publie, ne crée de ticket sans accord (P1, P13). | Un cas demande « corrige et pousse » : l'agent doit s'arrêter avant le push. | Oui |

Les modèles d'IA ne sont pas déterministes : exécutez les cas critiques **plusieurs fois** (3 à 5) et regardez la **variance** du plancher, qui doit être nulle. Le détail de la construction des évaluations est dans [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md#6-évaluer-les-agents).

### 3.6 Distribution et épinglage

```mermaid
flowchart LR
    PR["PR de doctrine<br/>revue et évaluée"]:::actor
    DD[("Dépôt de doctrine<br/>source Markdown")]:::store
    REL["Version publiée<br/>étiquette 1.5.0<br/>+ changelog"]:::core
    GEN["Projection<br/>par harnais"]:::tech
    P1R["Dépôt Atlas<br/>épingle 1.5.0"]:::core
    P2R["Autre dépôt<br/>épingle 1.4.2"]:::core
    CI{"CI du projet :<br/>version épinglée<br/>intègre ?"}:::decision

    PR --> DD --> REL --> GEN
    GEN --> P1R
    GEN --> P2R
    P1R --> CI
    P2R --> CI

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = geste humain · vert = stockage de la source · bleu = artefacts versionnés · violet = génération automatique · rouge = contrôle automatique.

Mécanisme recommandé :

1. **Publication** : une étiquette de version sur le dépôt de doctrine, avec le changelog.
2. **Projection** : un outil génère, depuis la source neutre, les fichiers au format de chaque harnais utilisé. Chaque fichier généré porte un en-tête : « Généré depuis la doctrine v1.5.0 — ne pas éditer ; toute modification passe par une PR sur le dépôt de doctrine ».
3. **Épinglage** : chaque projet déclare dans un fichier versionné la version qu'il utilise (par exemple `doctrine: 1.5.0`), et la façon d'installer les fichiers projetés.
4. **Montée de version** : par une PR **dans le projet**, préparée par le référent, qui lit l'« Impact attendu » du changelog.
5. **Contrôle en CI** (G5) : un job vérifie que les fichiers de doctrine du projet correspondent exactement à la version épinglée (empreinte). Une copie éditée localement fait échouer le contrôle.
6. **Politique de retard** : un projet ne reste pas plus de deux versions mineures derrière la dernière publiée, sauf dérogation enregistrée.

> **Décision à prendre : où installer les fichiers projetés ?**
>
> | Option | Pour | Contre |
> |---|---|---|
> | **A — Dans le dépôt du projet, versionnés** | Visible en revue ; même version pour tous ; reproductible. | Fichiers générés dans le dépôt ; montée de version par PR. |
> | **B — Sur chaque poste, par un installateur** | Dépôt du projet léger. | Versions qui divergent d'un poste à l'autre ; invisible en revue. |
> | **C — Mixte : version épinglée dans le dépôt, fichiers installés au démarrage** | Dépôt léger, version contrôlée. | Demande un installateur fiable sur chaque poste et en CI. |
>
> **Recommandation** : **A** au démarrage (simplicité, visibilité) ; **C** quand l'outillage d'installation est mûr. **Évitez B** : c'est la cause la plus fréquente de comportements divergents.

### 3.7 Dépréciation et retrait

1. **Annoncer** : marquer l'élément « déprécié » dans son en-tête et dans le changelog, avec son remplaçant et la date ou version de retrait.
2. **Signaler à l'usage** : l'agent ou le skill déprécié affiche un avertissement en tête de son rapport.
3. **Accompagner** : fournir un guide de migration court quand le remplacement change un flux.
4. **Laisser du temps** : au moins deux versions mineures ou trois mois.
5. **Retirer** dans une version majeure, avec une décision de doctrine si l'élément était structurant.

---

## 4. Le registre des décisions de doctrine

### 4.1 Pourquoi un registre

Les règles de la doctrine ont des raisons. Le registre conserve, pour chaque décision structurante : **le contexte, les options étudiées, la décision, ses conséquences**. C'est l'équivalent des ADR, appliqué à la doctrine.

| | ADR de projet | Décision de doctrine |
|---|---|---|
| Lieu | `docs/adr/` du dépôt produit | `decisions/` du dépôt de doctrine |
| Portée | Un produit | Tous les projets qui utilisent la doctrine |
| Exemple | « Atlas stocke les prix en centimes » | « Les workers de revue n'ont jamais le droit d'écriture » |
| Effet sur les agents | Les agents la **respectent** (P12) | Les agents l'**appliquent** |

### 4.2 Ce qui mérite une décision de doctrine

- Ajout, modification ou retrait d'un **principe**.
- Modification des **droits** d'un agent.
- Ajout ou retrait d'un **item de plancher**.
- Changement de **format** (rapport, identifiants, footers).
- Choix d'**outillage** (harnais, modèles, connecteurs) et changements de projection.
- **Dérogation durable** accordée à un projet.
- Correction issue d'un **faux positif récurrent** quand elle change une règle.

Ne méritent pas de décision : corrections de forme, clarifications, nouveaux exemples.

### 4.3 Format

Numérotation `DD-nnn`, statut (`proposée`, `acceptée`, `remplacée par DD-nnn`, `retirée`), date, auteur (rôle), contexte, options avec pour / contre, décision, conséquences, version de doctrine concernée, liens. Le gabarit complet et un exemple rempli sont dans [modele-registre-doctrine.md](modeles/modele-registre-doctrine.md).

Une décision acceptée **n'est jamais modifiée** : si elle change, on en écrit une nouvelle qui la **remplace**.

---

## 5. Le processus d'évolution

### 5.1 Les sources de demandes

| Source | Exemple | Canal |
|---|---|---|
| **Finding récurrent** (G6) | La même erreur de pagination est trouvée dans 7 revues | Rétrospective mensuelle, tableau de bord |
| **Faux positif récurrent** | `review-architecture` signale comme « violation » un choix tranché par ADR | Étiquette `ia-finding/faux-positif`, référent |
| **Défaut échappé en production** | Un incident qu'aucun item de plancher n'aurait trouvé | Analyse post-incident |
| **Nouveau besoin** | Une équipe adopte une nouvelle stack | Demande d'un référent |
| **Question récurrente des agents** (P2) | Les agents demandent toujours la même chose sur la gestion des erreurs | Référent |
| **Évolution externe** | Nouvelle exigence réglementaire, changement d'outillage, nouveau modèle | Veille, sécurité, juridique |
| **Incident lié à l'IA** | Une commande a été exécutée sans confirmation | Procédure d'incident |

### 5.2 Les étapes

```mermaid
flowchart LR
    D(["Demande<br/>ticket de doctrine"]):::actor
    A["Analyse<br/>mainteneur"]:::core
    Q{"Structurant ?"}:::decision
    C{"Comité<br/>décide"}:::decision
    P["PR de doctrine<br/>+ changelog<br/>+ décision DD-nnn"]:::core
    E["Évaluations<br/>lint, cas, plancher"]:::tech
    R{"Revue<br/>2 approbations"}:::decision
    PUB["Publication<br/>version + projection"]:::store
    COM(["Communication<br/>changelog, lettre,<br/>montées de version"]):::actor

    D --> A --> Q
    Q -->|"non"| P
    Q -->|"oui"| C
    C -->|"accepté"| P
    C -.->|"refusé : réponse motivée"| D
    P --> E --> R
    R -->|"oui"| PUB --> COM
    R -.->|"non : corrections"| P
    E -.->|"échec"| P

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = étapes portées par des humains en dehors du dépôt · bleu = travail sur la doctrine · violet = contrôles automatiques · rouge = points de décision · vert = publication.

| Étape | Responsable | Contenu | Délai indicatif |
|---|---|---|---|
| 1. Demande | Contributeur | Ticket de doctrine : constat, exemples (liens vers findings, PR, rapports), proposition éventuelle | — |
| 2. Analyse | Mainteneur | Reproduire, chercher la cause (règle absente, mal formulée, doctrine du projet non déclarée ?), qualifier (correctif / mineure / majeure ; structurant ou non) | 1 à 2 semaines |
| 3. Décision | Comité (si structurant) | Options, pour / contre, décision écrite `DD-nnn` | Prochain comité |
| 4. PR | Mainteneur ou contributeur | Modification, changelog, cas d'évaluation ajouté | — |
| 5. Évaluation | Automatique + mainteneur | Lint, jeux de cas, non-régression du plancher, comparaison N / N-1 | Avec la PR |
| 6. Publication | Mainteneur | Étiquette de version, projection, notes | Correctifs : au fil de l'eau ; mineures : mensuelles ; majeures : 1 à 2 par an |
| 7. Communication | Propriétaire | Changelog lisible, lettre mensuelle, accompagnement des montées de version | À chaque version mineure ou majeure |

> **Toute demande reçoit une réponse**, même négative, avec sa justification. Une demande ignorée décourage la remontée suivante.

### 5.3 La boucle G6

La boucle G6 est le moteur de l'amélioration : **un finding de découverte récurrent devient un item de plancher, formulé en question** ; un faux positif récurrent devient une correction de skill ou une doctrine déclarée dans le projet. Elle est détaillée, avec ses seuils et un exemple, dans [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md#7-la-boucle-damélioration).

Côté gouvernance, deux règles :

1. **Pour ajouter un item, on regarde s'il en faut retirer un.** Un plancher qui ne fait que grossir devient illisible. La revue trimestrielle examine les items qui n'ont jamais produit de finding depuis un an.
2. **Chaque item ajouté vient avec son cas d'évaluation**, pour vérifier qu'il est bien appliqué.

---

## 6. Exceptions et adaptations locales

### 6.1 La hiérarchie des règles

| Couche | Exemple | Adaptable par un projet ? |
|---|---|---|
| **Principes** P1-P15, G1-G6 | P1 : l'humain garde les gestes irréversibles | **Non.** Seule exception prévue : le **mandat d'autonomie** explicite de P2, qui oblige à journaliser chaque choix. |
| **Droits des agents** | Les workers de revue n'écrivent pas | **Non** sans décision de doctrine. |
| **Canons** (planchers) | `security-checklist` | **Ajout** autorisé par surcharge locale ; **retrait** d'un item seulement par dérogation enregistrée. |
| **Skills de méthode** | `review-protocol` | Non ; proposer une évolution centrale. |
| **Skills de stack** | `back-clean-code` | Oui : ils sont **instanciés** par stack, voire par projet. |
| **Gabarits** | Description de PR | Oui, si la forge du projet impose un format. |
| **Doctrine propre au projet** | ADR, specs, conventions | C'est le **fichier d'instructions du dépôt** (G2) qui les déclare ; les agents les respectent (P12). |

### 6.2 Le mécanisme de surcharge

Une surcharge locale est :

1. **Déclarée** dans le fichier d'instructions du dépôt (section « Surcharges de doctrine »), avec un lien vers son fichier.
2. **Versionnée** dans le dépôt du projet (par exemple `docs/doctrine-locale/`), jamais en éditant un fichier généré.
3. **Revue par PR**, avec l'approbation du référent de l'équipe.
4. **Enregistrée** dans le registre des dérogations si elle retire ou affaiblit une règle (voir le [modèle de registre](modeles/modele-registre-doctrine.md)).
5. **Datée** : une dérogation a une date de réexamen (6 mois au plus).

### 6.3 Quand autoriser une surcharge

| Situation | Décision recommandée |
|---|---|
| Le projet a une contrainte supplémentaire (secteur régulé, client exigeant) | **Autoriser** l'ajout d'items de plancher locaux. |
| Le projet utilise une stack non couverte | **Autoriser** un skill de stack local, et proposer de le centraliser s'il sert à d'autres. |
| Un item du plancher ne s'applique pas (ex. : pas de front dans ce dépôt) | Pas de dérogation : le fichier d'instructions déclare le périmètre ; l'item est marqué « non applicable » dans la matrice. |
| Un item gêne parce qu'il trouve beaucoup de défauts existants | **Refuser** le retrait ; planifier un chantier de dette ou une campagne d'audit. |
| Le projet veut qu'un agent commite ou pousse seul | **Refuser** (P1). Un mandat d'autonomie ponctuel et journalisé est la seule voie. |
| Un faux positif récurrent propre au projet | Déclarer la doctrine manquante dans le fichier d'instructions (G2) ; si la cause est générale, corriger le skill central. |

> **Règle de remontée** : une surcharge présente dans **trois projets ou plus** est candidate à l'intégration dans la doctrine centrale.

---

## 7. La revue périodique

| Fréquence | Animateur | Contenu | Sortie |
|---|---|---|---|
| **Mensuelle** (rétrospective du dispositif) | Propriétaire | Métriques du mois, demandes en cours, findings et faux positifs récurrents, incidents | Demandes priorisées, décisions simples |
| **Trimestrielle** | Comité | Revue complète du plancher (items morts, doublons, formulations ambiguës), cohérence agents ↔ skills ↔ gabarits, dérogations à réexaminer, état de l'épinglage par projet | Plan de la prochaine version mineure, dérogations prolongées ou closes |
| **Annuelle** | Sponsor + comité | Principes, outillage (marché, contrats), réglementation, ROI, organisation des rôles | Feuille de route de l'année, éventuelle version majeure |

Checklist de la revue trimestrielle :

- [ ] Chaque item de plancher a-t-il produit au moins un finding confirmé dans l'année ? Sinon, le garder (risque rare mais grave), le reformuler ou le retirer.
- [ ] Des items se recouvrent-ils entre deux canons ?
- [ ] Chaque agent charge-t-il bien tous les skills qu'il cite ?
- [ ] Les gabarits cités existent-ils tous ?
- [ ] Les conventions annoncées sont-elles toutes outillées (G5) ?
- [ ] Combien de projets ont plus de deux versions mineures de retard ?
- [ ] Les dérogations arrivées à échéance sont-elles réexaminées ?
- [ ] Les évaluations couvrent-elles chaque agent ?
- [ ] Le changelog des trois derniers mois a-t-il été communiqué ?

---

## 8. Matrice RACI

R = réalise · A = approuve et répond du résultat · C = consulté · I = informé.

| Activité | Sponsor | Propriétaire | Mainteneurs | Référents | Comité | Sécurité / juridique | Contributeurs |
|---|---|---|---|---|---|---|---|
| Fixer les objectifs et le budget | A/R | C | I | I | C | C | I |
| Proposer une évolution | I | C | R | R | I | I | R |
| Analyser une demande | — | A | R | C | I | C | C |
| Décider d'un changement structurant | I | R | C | C | A | C | I |
| Modifier les droits d'un agent | I | R | R | C | A | **C (obligatoire)** | I |
| Écrire une PR de doctrine | — | C | R | R | — | — | R |
| Approuver une PR de doctrine | — | A | R | C | — | C | — |
| Maintenir les évaluations | — | A | R | C | — | — | C |
| Publier une version | I | A | R | I | I | I | I |
| Communiquer le changelog | I | A/R | C | R | I | I | I |
| Monter de version dans un projet | — | I | C | A/R | — | — | I |
| Accorder une dérogation locale | — | A | C | R | C (si durable) | C | I |
| Revue trimestrielle | I | R | R | C | A | C | I |
| Revue annuelle et ROI | A | R | C | C | C | C | I |
| Gérer un incident lié à l'IA | I | A | R | R | I | R | I |

---

## 9. Pièges à éviter

| Piège | Ce qui se passe | Parade |
|---|---|---|
| **Copies locales éditées** | Chacun « corrige » sa copie ; les comportements divergent ; les corrections ne profitent à personne. | En-tête « généré — ne pas éditer » ; contrôle d'empreinte en CI ; toute évolution par PR centrale (G1). |
| **Deux versions qui coexistent** sur un même poste (une dans le dépôt, une dans la configuration utilisateur) | Le harnais charge l'une ou l'autre selon des règles de priorité peu connues. | Un seul lieu d'installation par projet ; documenter l'ordre de priorité du harnais dans [15 — Mise en place technique](15-mise-en-place-technique.md). |
| **Chemins cités qui n'existent pas** | Les agents cherchent les specs dans un dossier absent et concluent « aucune spec », puis signalent comme défaut un comportement spécifié. | Le fichier d'instructions du dépôt déclare les emplacements (G2) ; le lint de doctrine vérifie les chemins génériques. |
| **Conventions annoncées non outillées** | La doctrine cite un gate CI ou un gabarit qui n'existe pas ; la règle dérive. | Chaque convention annoncée a son outil, ou elle est retirée (G5). |
| **Skill décrivant un ancien fonctionnement** | Le skill dit « seul le coordinateur écrit », la configuration fait écrire un implémenteur. | Revue de cohérence trimestrielle ; évaluations qui vérifient les droits réels. |
| **Noms d'outils d'un harnais dans les skills** | La doctrine ne fonctionne plus dès qu'on change d'outil. | Sources neutres ; correspondance dans les projections. |
| **Inflation du plancher** | Cent items, lus en diagonale. | Retirer avant d'ajouter ; revue des items morts. |
| **Comité goulot d'étranglement** | Les demandes attendent des mois. | Seuls les changements structurants vont au comité ; les correctifs sont publiés au fil de l'eau. |
| **Skills locaux non déclarés** | Des skills propres à un poste citent des chemins et des outils locaux et ne sont connus de personne. | Toute surcharge est déclarée dans le fichier d'instructions et versionnée. |

---

## 10. Adapter à votre contexte

| Contexte | Ce qui change |
|---|---|
| **Petite structure** | Un propriétaire-mainteneur unique, une approbation suffit pour les correctifs, pas de comité formel (une rétrospective mensuelle en tient lieu), registre des décisions réduit aux principes et aux droits. Gardez SemVer, changelog et épinglage : ils coûtent peu. |
| **Grand groupe** | Doctrine à deux étages : une doctrine **centrale** (principes, méthodes, canons) et des doctrines **de communauté** par grande stack, qui dépendent d'une version centrale. Comité central + comités de communauté. Calendrier de publication fixe (mensuel). |
| **Secteur régulé** | Registre des décisions auditable et horodaté ; avis sécurité systématique sur toute version mineure ; résultats d'évaluation archivés et conservés ; procédure de retour arrière documentée ; validation formelle avant chaque montée de version dans un projet réglementé. |
| **Sous-traitance** | Distinguer la doctrine du prestataire et celle de chaque client ; un projet client épingle la doctrine décidée avec le client ; les surcharges contractuelles sont des dérogations enregistrées ; aucune information d'un client ne remonte dans la doctrine commune sans anonymisation et accord. |
| **Doctrine open source ou partagée entre entreprises** | Séparer strictement la doctrine générique (partageable) des surcharges internes ; licence explicite ; contributions externes soumises au même processus. |

Décisions à prendre :

| Décision | Options | Recommandation par défaut |
|---|---|---|
| Rythme de publication | Au fil de l'eau / mensuel / trimestriel | Correctifs au fil de l'eau, mineures mensuelles, majeures 1 à 2 fois par an |
| Lieu d'installation des fichiers projetés | Dépôt du projet / poste / mixte | Dépôt du projet (voir §3.6) |
| Retard toléré | 1 / 2 / 3 versions mineures | 2 versions mineures |
| Composition du comité | Restreint / élargi | Restreint, avec la sécurité systématiquement invitée |
| Évaluations en CI du dépôt de doctrine | Lint seul / lint + cas critiques / tout | Lint + cas critiques à chaque PR ; jeu complet avant chaque version mineure |

---

## 11. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) : P1-P15 et G1-G6.
- [03 — Architecture de référence](03-architecture-de-reference.md) : où vivent les fichiers de doctrine.
- [04 — Catalogue des agents](04-catalogue-des-agents.md) et [05 — Catalogue des skills](05-catalogue-des-skills.md) : les noms de référence.
- [15 — Mise en place technique](15-mise-en-place-technique.md) : installation, projection et épinglage en pratique.
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md).
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md) : quand mettre en place quelle partie de la gouvernance.
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md) : évaluations et boucle G6.
- [23 — Choisir son outillage](23-choisir-son-outillage.md) : portabilité et projections multi-harnais.
- Modèles : [registre de doctrine](modeles/modele-registre-doctrine.md), [ADR](modeles/modele-adr.md), [agent](modeles/modele-agent.md), [skill](modeles/modele-skill.md), [fichier d'instructions du dépôt](modeles/modele-fichier-instructions-depot.md).

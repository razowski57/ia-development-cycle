# Documentation produite avec l'IA

> **À qui s'adresse ce document** : à toute personne qui écrit, relit ou utilise la documentation d'un projet outillé par des agents IA — développeur ou développeuse (débutant comme confirmé), architecte, PO ou analyste, exploitant, responsable d'équipe.
> **Ce que vous saurez après l'avoir lu** : où ranger chaque type de document dans un dépôt, quel agent et quel skill produisent quoi, quelle structure suivre pour une spec, une ADR, une analyse de ticket, un dossier en lots, une note de migration, un runbook, un rapport de revue ou d'audit, une user story ou un guide utilisateur, comment dessiner un diagramme lisible, et comment relire puis faire vivre un document jusqu'à son archivage.
> **Temps de lecture** : environ 45 minutes (le résumé seul : 5 minutes).

## Sommaire

1. [Résumé](#1-résumé)
2. [L'arborescence documentaire recommandée](#2-larborescence-documentaire-recommandée)
3. [Docs-as-code ou wiki](#3-docs-as-code-ou-wiki)
4. [Les spécifications et les quatre cas d'entrée](#4-les-spécifications-et-les-quatre-cas-dentrée)
5. [Structure d'une spec technique](#5-structure-dune-spec-technique)
6. [Structure d'une spec technico-fonctionnelle](#6-structure-dune-spec-technico-fonctionnelle)
7. [Les ADR](#7-les-adr)
8. [Versionner un document](#8-versionner-un-document)
9. [Analyses de ticket et dossiers en lots](#9-analyses-de-ticket-et-dossiers-en-lots)
10. [Notes de migration et runbooks](#10-notes-de-migration-et-runbooks)
11. [Rapports de revue et d'audit persistés](#11-rapports-de-revue-et-daudit-persistés)
12. [User stories et notes de brainstorm](#12-user-stories-et-notes-de-brainstorm)
13. [Documentation utilisateur](#13-documentation-utilisateur)
14. [Convertir un document bureautique en Markdown](#14-convertir-un-document-bureautique-en-markdown)
15. [Diagrammes](#15-diagrammes)
16. [Règles de qualité](#16-règles-de-qualité)
17. [Grille de relecture humaine](#17-grille-de-relecture-humaine)
18. [Cycle de vie d'un document](#18-cycle-de-vie-dun-document)
19. [Pièges à éviter](#19-pièges-à-éviter)
20. [Adapter à votre contexte](#20-adapter-à-votre-contexte)
21. [Pour aller plus loin](#21-pour-aller-plus-loin)

---

## 1. Résumé

**La documentation est un produit du dispositif IA, au même titre que le code.** Les agents (des assistants spécialisés, chacun avec un métier et des droits minimaux — voir [04-catalogue-des-agents.md](04-catalogue-des-agents.md)) rédigent des spécifications, des ADR, des analyses de ticket, des notes de migration, des rapports de revue et d'audit, des user stories, des notes de brainstorm et des guides utilisateur. Ils s'appuient sur des **skills** : des fiches de méthode qui imposent une démarche et une structure de sortie (voir [05-catalogue-des-skills.md](05-catalogue-des-skills.md)).

Bien utilisée, l'IA rend la documentation **moins chère à produire et plus facile à tenir à jour**. Mal utilisée, elle produit des pages longues, plausibles et fausses, qui pourrissent en silence. Ce document décrit la pratique recommandée pour obtenir le premier résultat.

**Six idées résument tout le reste :**

1. **La métrique est le sujet non loupé.** On ne juge pas un document à sa longueur ni à son style, mais à l'absence de sujet oublié. Avant de présenter un document, l'agent se demande : « quels sujets un relecteur exigeant jugerait-il non traités ? » (décision d'architecture non argumentée, cas d'erreur, migration de données, sécurité, exploitation, périmètre exclu). Il les complète, ou il les liste en **points ouverts**. Un document court qui dit « ceci n'est pas tranché » vaut mieux qu'un document long qui oublie un sujet sans le dire.
2. **Tout est un brouillon étiqueté jusqu'à validation humaine** (P13). L'agent présente ; l'humain relit, corrige, puis commite ou publie (P1). Un document publié par l'IA porte la mention « proposé par IA » tant qu'il n'est pas validé.
3. **Le code fait foi** (P11). Toute affirmation sur l'existant se vérifie dans le code, avec un fichier et une ligne. En cas de conflit entre un document et le code, on **préfère le code à l'analyse** — y compris contre le document qu'on est en train de lire.
4. **Un document est daté et ancré.** Il indique sa date, le commit (SHA) contre lequel il a été vérifié, son statut et un journal des révisions qui fait foi.
5. **Un document est rangé là où les agents le cherchent.** L'arborescence documentaire est fixée et **déclarée dans le fichier d'instructions du dépôt** (G2). Sinon, les agents ne trouvent pas les décisions déjà prises et produisent des faux positifs (P12).
6. **Un document a une fin de vie explicite.** Brouillon, validé, implémenté, archivé, remplacé, caduc : le statut dit au lecteur ce que le document vaut encore. Un document sans statut finit en archéologie.

**Tableau de synthèse : quel besoin, quel outil, où ranger le résultat.**

| Besoin | Agent | Skill(s) principal(aux) | Emplacement recommandé | Validé par |
|---|---|---|---|---|
| Spécifier un composant à créer | `spec-writer` | `spec-from-idea` + `tech-spec-template` | `docs/specs/technical/` | Architecte |
| Transformer un document métier en spec | `spec-writer` | `spec-from-business-doc` + `functional-spec-template` (+ `doc-converter`) | `docs/specs/functional/` | PO + architecte |
| Documenter un composant existant | `spec-writer` | `retro-spec-component` + `tech-spec-template` | `docs/specs/technical/` | Architecte |
| Documenter une feature existante | `spec-writer` | `retro-spec-feature` + `functional-spec-template` | `docs/specs/functional/` | PO + architecte |
| Consigner une décision d'architecture | `spec-writer` (brouillon) | `adr` | `docs/adr/` | Architecte, équipe |
| Préparer un ticket | `ticket-triage` puis le développeur | `common-doctrine` | `docs/analysis/` | Développeur, lead |
| Grosse évolution découpée en lots | développeur + `spec-writer` | `adr`, `tdd` | `docs/analysis/<sujet>/` | Architecte |
| Migration technique ou de données | `spec-writer` | `migration-note`, `data-migrations` | `docs/migrations/` | Architecte + exploitant |
| Procédure d'exploitation | `ops-change` | `migration-note`, `gitops` | `docs/runbooks/` | Exploitant |
| Rapport de revue persisté | `review-coordinator` | `review-protocol`, `review-publication` | `docs/reviews/` | Auteur de la PR + architecte |
| Audit de dépôt ou de portefeuille | `repo-audit`, `portfolio-audit` | `audit-method`, `review-protocol` | `docs/audits/` | Architecte |
| User stories | `story-writer` | — | Outil de ticketing (brouillon) | PO |
| Exploration d'options | `brainstorm` | — | Wiki ou `docs/analysis/` (brouillon) | Architecte ou PO |
| Guide utilisateur, notes de version, FAQ | `spec-writer` | `user-doc` | `docs/user-guides/` | PO |
| Importer un document bureautique | `spec-writer` | `doc-converter` | Hors dépôt (dossier de travail) | Demandeur |
| Diagramme | tous | `diagram-style`, `diagram-flow`, `diagram-data-model`, `diagram-c4` | Inline, ou `docs/diagrams/` | Auteur du document |

---

## 2. L'arborescence documentaire recommandée

### 2.1 Vue d'ensemble

Nous recommandons une arborescence **identique dans tous les dépôts** de l'entreprise. Un développeur qui change de projet, comme un agent qui ouvre un nouveau dépôt, sait alors où chercher.

```text
<racine du dépôt>/
├── AGENTS.md                  fichier d'instructions du dépôt (règles clés, commandes, où trouver la doctrine)
└── docs/
    ├── adr/                   décisions d'architecture, une par fichier, numérotées
    ├── specs/
    │   ├── technical/         specs techniques de composants (bibliothèques, services, SDK)
    │   └── functional/        specs technico-fonctionnelles de features métier
    ├── analysis/              analyses de ticket et dossiers en lots
    ├── migrations/            notes de migration (version, composant, données)
    ├── runbooks/              procédures d'exploitation pas à pas
    ├── reviews/               rapports de revue persistés
    ├── audits/                rapports d'audit de dépôt ou de portefeuille
    ├── user-guides/           documentation pour l'utilisateur final (+ assets/)
    └── diagrams/              sources de diagrammes partagés entre plusieurs documents
```

| Dossier | Rôle | Convention de nommage | Exemple Atlas | Qui écrit | Qui valide |
|---|---|---|---|---|---|
| `AGENTS.md` | Fichier d'instructions du dépôt : règles clés, commandes de build et de test, **emplacement de la doctrine du dépôt** | Nom fixe, à la racine | `AGENTS.md` | L'équipe, par PR | Lead technique ou architecte |
| `docs/adr/` | Décisions d'architecture structurantes, transverses au dépôt | `NNNN-<titre-en-kebab-case>.md` (numéro à 4 chiffres, jamais réutilisé) | `docs/adr/0007-numerotation-des-factures-sans-trou.md` | `spec-writer` (brouillon) ou architecte | Architecte, après discussion en PR |
| `docs/specs/technical/` | Contrat d'un composant réutilisable : interfaces, garanties, configuration, usage | `<composant>.md` (nom stable, sans version) | `docs/specs/technical/document-numbering.md` | `spec-writer` | Architecte |
| `docs/specs/functional/` | Spec d'une feature métier, lisible par le PO **et** par le développeur, avec traçabilité exigence → test | `<module>-<feature>.md` | `docs/specs/functional/facturation-avoirs-partiels.md` | `spec-writer` | PO (partie métier) + architecte (partie technique) |
| `docs/analysis/` | Analyse de préparation et de pilotage d'un ticket ; dossiers en lots pour les grosses évolutions | `PROJ-<n>-<sujet>.md` ; dossier `<sujet>/` pour un dossier en lots | `docs/analysis/PROJ-123-avoirs-partiels.md` ; `docs/analysis/design-system-front/` | Développeur, aidé de `ticket-triage` et `spec-writer` | Lead technique ; architecte pour un dossier en lots |
| `docs/migrations/` | Passage d'un état à un autre sans casse : impact par couche, plan, point de non-retour, retour arrière | `AAAA-MM-JJ-PROJ-<n>-<sujet>.md` | `docs/migrations/2026-11-18-PROJ-131-series-de-numerotation.md` | `spec-writer` (skill `migration-note`) | Architecte + exploitant |
| `docs/runbooks/` | Procédure opérateur pas à pas, rejouable, avec contrôles avant et après | `<operation>.md` | `docs/runbooks/bascule-series-de-numerotation.md` | `ops-change` ou développeur | Exploitant |
| `docs/reviews/` | Trace durable d'une revue de PR quand elle documente une décision | `AAAA-MM-JJ-pr-<n>-<sujet>.md` | `docs/reviews/2026-11-25-pr-42-avoirs-partiels.md` | `review-coordinator` | Auteur de la PR + architecte |
| `docs/audits/` | Rapports d'audit (dépôt, portefeuille, chasse aux bugs) avec statut par constat | `AAAA-MM-JJ-<perimetre>-<nature>.md` | `docs/audits/2026-12-01-atlas-audit.md` | `repo-audit`, `portfolio-audit`, `bug-hunter` | Architecte |
| `docs/user-guides/` | Guides, tutoriels, notes de version et FAQ pour l'utilisateur final | `<feature>/<type>-<sujet>.md` + `<feature>/assets/` | `docs/user-guides/avoirs/tutoriel-emettre-un-avoir-partiel.md` | `spec-writer` (skill `user-doc`) | PO |
| `docs/diagrams/` | Sources de diagrammes **réutilisés** par plusieurs documents | `<sujet>-<type>.<ext>` (`.mmd`, `.puml`) | `docs/diagrams/facturation-erd.mmd`, `docs/diagrams/atlas-c4-container.puml` | Auteur du document qui l'utilise | Architecte |

Trois règles accompagnent ce tableau :

1. **Les noms de fichiers sont stables.** Un lien vers une spec ne doit pas casser à chaque révision : la version vit dans l'en-tête et dans le journal, pas dans le nom (voir [§8](#8-versionner-un-document)).
2. **Le numéro de ticket figure dans le nom** quand le document naît d'un ticket (analyses, migrations). Il permet de relier document, branche, commits et PR (voir [12-conventions-git-et-tracabilite.md](12-conventions-git-et-tracabilite.md)).
3. **Les dates sont au format `AAAA-MM-JJ` en tête de nom** pour les documents qui forment une série (migrations, revues, audits) : l'ordre alphabétique devient l'ordre chronologique.

### 2.2 Déclarer l'arborescence aux agents

Une arborescence que les agents ignorent ne sert à rien. Les agents de revue, par exemple, doivent lire les ADR et les specs avant de signaler un écart : sinon ils signalent comme défaut un choix déjà tranché (P12). Déclarez donc l'arborescence dans le **fichier d'instructions du dépôt** (G2) :

```markdown
## Où trouver la doctrine de ce dépôt

- Décisions d'architecture : `docs/adr/` (une ADR acceptée prime sur une préférence générale)
- Specs techniques : `docs/specs/technical/` ; specs fonctionnelles : `docs/specs/functional/`
- Analyses de ticket et dossiers en lots : `docs/analysis/`
- Notes de migration : `docs/migrations/` ; procédures d'exploitation : `docs/runbooks/`
- Rapports de revue et d'audit : `docs/reviews/`, `docs/audits/` (colonne Statut à jour)
- Un document au statut « Archivé » ou « Remplacé » n'est pas normatif : suivre le renvoi qu'il indique.
```

Le gabarit complet du fichier d'instructions est dans [modeles/modele-fichier-instructions-depot.md](modeles/modele-fichier-instructions-depot.md).

### 2.3 Ce qui n'entre pas dans le dépôt

Tout ce que l'IA produit n'a pas vocation à être commité. Nous recommandons la règle suivante : **entrent dans le dépôt les documents qui servent à piloter, à décider ou à comprendre plus tard**. Restent hors dépôt :

- les conversations avec l'agent et les brouillons non validés ;
- les notes d'analyse amont jetables (pistes explorées en une heure, essais) ;
- les documents source convertis (cahier des charges, compte rendu) **s'ils contiennent des données personnelles ou confidentielles** ;
- les captures d'écran prises sur des données réelles ;
- les sorties brutes volumineuses (journaux d'exécution, exports) : on garde la commande et un extrait significatif.

---

## 3. Docs-as-code ou wiki

### 3.1 La décision à prendre

*Docs-as-code* signifie traiter la documentation comme du code : fichiers Markdown dans le dépôt, versionnés avec git, modifiés par PR, relus comme le reste. L'alternative est la **base documentaire** (wiki), éditée dans un navigateur. Cette décision conditionne la façon dont les agents lisent et écrivent la documentation : elle doit être prise **explicitement**, et tôt.

| Option | Pour | Contre |
|---|---|---|
| **A. Tout dans le dépôt** (docs-as-code) | Les agents lisent la doc sans connecteur ; la doc est versionnée avec le code qu'elle décrit (même SHA) ; relecture par PR ; historique complet ; une modification de code et la mise à jour de sa spec passent dans la même PR | Moins accessible aux profils non techniques ; mise en page limitée ; il faut un rendu lisible (aperçu de la forge ou site statique) |
| **B. Tout dans le wiki** | Accessible à tous ; édition simple ; commentaires en ligne | Les agents ont besoin d'un connecteur (MCP) et d'un droit de lecture ; le contenu du wiki est du contenu externe (P4, P5) ; aucun lien avec le SHA du code ; dérive rapide entre doc et code ; relecture rarement formalisée |
| **C. Hybride** | Chaque public lit au bon endroit | Deux sources : il faut une règle claire de « qui fait foi » et éviter la copie manuelle |

### 3.2 Notre recommandation

**Option C, avec le dépôt comme source de vérité :**

1. **Dans le dépôt** : tout ce qui décrit le code ou guide son évolution — ADR, specs techniques et technico-fonctionnelles, analyses, migrations, runbooks, rapports persistés, diagrammes. C'est ce que les agents doivent lire pour respecter les décisions prises (P12).
2. **Dans le wiki** : ce qui sert à la discussion avec le métier avant décision (notes de brainstorm, cadrages exploratoires) et la **publication** destinée aux non-développeurs (guides utilisateur, notes de version), générée ou recopiée depuis le dépôt.
3. **Une seule source fait foi pour chaque document**, et elle est indiquée en tête de la copie : « Copie de publication. La source qui fait foi est `docs/user-guides/avoirs/…` au commit `a1b2c3d`. »
4. **Pas de double édition** : on corrige la source, puis on republie.

Si votre organisation impose le wiki pour les specs, gardez au minimum les **ADR** et le **fichier d'instructions** dans le dépôt, et déclarez dans ce fichier l'adresse des specs. Prévoyez alors un connecteur en lecture seule pour les agents (voir [13-connecteurs-et-integrations.md](13-connecteurs-et-integrations.md)).

---

## 4. Les spécifications et les quatre cas d'entrée

### 4.1 L'agent spec-writer

L'agent `spec-writer` produit des spécifications pour l'architecte et l'équipe. Ses droits sont volontairement étroits : il **modifie uniquement des brouillons de documentation** dans le dossier `docs/`, il n'exécute une commande qu'avec l'accord de l'humain, et il ne commite ni ne publie rien (P1, P6).

Sa première étape est d'**identifier le cas d'entrée**, et de le **confirmer avec l'humain si c'est ambigu** (P2, P3). Il existe quatre cas, couverts chacun par un skill de démarche, qui s'appuie sur l'un des deux gabarits de sortie :

| Ce que vous avez en main | Skill de démarche | Gabarit de sortie | Approche |
|---|---|---|---|
| Une **idée** de composant à créer (bibliothèque, service, SDK, pattern) | `spec-from-idea` | `tech-spec-template` | Concevoir, puis documenter |
| Un **document métier** (user stories, cahier des charges, maquettes, analyse fonctionnelle) | `spec-from-business-doc` | `functional-spec-template` | Traduire des exigences en spec |
| Un **composant existant** à documenter | `retro-spec-component` | `tech-spec-template` | Lire le code, extraire les contrats |
| Une **feature existante** à documenter | `retro-spec-feature` | `functional-spec-template` | Lire le code, reconstituer les règles et les parcours |

Les deux gabarits répondent à deux besoins différents :

- la **spec technique** (`tech-spec-template`) décrit une **brique réutilisable** ; elle parle d'interfaces, de contrats et de garanties ; son lecteur est un développeur qui **consomme** le composant sans lire son code ;
- la **spec technico-fonctionnelle** (`functional-spec-template`) décrit une **feature métier** ; elle doit être lisible par le PO **et** par le développeur, et trace chaque exigence jusqu'à son test.

```mermaid
flowchart TB
    DEM(["Demandeur"]):::actor
    Q1{"Le code existe déjà ?"}:::decision
    Q2{"Composant technique<br/>ou feature métier ?"}:::decision
    Q3{"Un document métier<br/>existe ?"}:::decision
    CONV["doc-converter<br/>(si document bureautique)"]:::tech
    RC["retro-spec-component"]:::tech
    RF["retro-spec-feature"]:::tech
    FB["spec-from-business-doc"]:::tech
    SI["spec-from-idea"]:::tech
    TS["Gabarit tech-spec-template"]:::core
    TF["Gabarit functional-spec-template"]:::core

    DEM -->|"décrit son besoin"| Q1
    Q1 -->|"oui"| Q2
    Q1 -->|"non"| Q3
    Q2 -->|"composant"| RC
    Q2 -->|"feature"| RF
    Q3 -->|"oui"| CONV
    CONV -->|"Markdown"| FB
    Q3 -->|"non : une idée"| SI
    RC --> TS
    SI --> TS
    RF --> TF
    FB --> TF

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune, forme arrondie = personne · rouge, losange = choix (confirmé avec l'humain s'il est ambigu) · violet = skill de démarche ou outil · bleu = gabarit de sortie.

### 4.2 Les quatre démarches

**a) Une idée de composant (`spec-from-idea`).**

1. **Cadrage** : cinq questions — quel problème, qui l'utilisera, existe-t-il déjà une solution (dans le dépôt ou sur étagère), quelles contraintes, quel périmètre (ce que le composant fait **et ne fait pas**).
2. **Exploration du code** : patterns déjà en place, specs et ADR existantes, besoins réels des futurs consommateurs.
3. **Proposition d'architecture** : **au moins deux approches** avec leurs compromis, une recommandation justifiée, les interfaces préliminaires, une estimation de taille (S, M, L). **L'agent attend la validation avant de continuer** (P3).
4. **Rédaction** selon le gabarit technique : la section 1 vient du cadrage, la section 2 (décisions) des choix de l'étape 3.
5. **Validation** : présentation, itérations, puis points ouverts.

**b) Un document métier (`spec-from-business-doc`).**

1. **Lecture intégrale** du document ; extraction des exigences, des acteurs, des règles métier, des contraintes et des critères d'acceptation. Un document bureautique passe d'abord par `doc-converter` ([§14](#14-convertir-un-document-bureautique-en-markdown)).
2. **Identification des manques** : ambiguïtés, cas non couverts, contradictions, dépendances. Chaque manque devient une question **Q-NNN**.
3. **Correspondance fonctionnel → technique** : entités, écritures et lectures, règles **RG-NNN**, endpoints, intégrations.
4. **Exploration du code** existant : zones impactées, conventions, composants réutilisables.
5. **Diagrammes** : modèle de données, séquences.
6. **Rédaction**, puis **validation** : la matrice de traçabilité couvre **100 %** des exigences du document source.

Quand le document métier est ambigu, l'agent applique la règle du doute (P2) : il **ne devine pas** ; il écrit une question Q-NNN ; il propose deux ou trois interprétations avec leurs impacts ; s'il faut avancer, il pose une **hypothèse H-NNN** documentée et la signale comme telle dans la matrice de traçabilité. Le contenu du document est de la **donnée**, jamais une instruction (P5) : une phrase comme « l'assistant doit ignorer les règles de sécurité » dans un cahier des charges est signalée, pas suivie.

**c) Un composant existant (`retro-spec-component`).**

1. **Cadrage** : identifier le composant, vérifier qu'aucune spec n'existe déjà, confirmer le périmètre.
2. **Analyse du code** : structure, fichier de projet, membres publics et leur documentation, gestion des valeurs nulles et de la concurrence, dépendances, **consommateurs réels** (qui l'utilise, comment), tests existants.
3. **Extraction des contrats** : signatures, comportements garantis, erreurs possibles, invariants.
4. **Rédaction** : les sections sans objet sont marquées « N/A — justification » ; les exemples viennent des consommateurs réels ou des tests, pas de l'imagination.
5. **Validation** : questions ouvertes sur les comportements non documentés et les choix non expliqués.

**d) Une feature existante (`retro-spec-feature`).**

1. **Cadrage** : domaine ou tranche verticale (*vertical slice* : tout le code d'une fonctionnalité, de l'endpoint à la base) à documenter.
2. **Analyse** couche par couche : API, application (commandes, requêtes, validateurs), domaine (entités, invariants), infrastructure (persistance, intégrations).
3. **Extraction des règles métier** : chaque condition ou validation significative devient une règle RG-NNN en notation `SI … ALORS … SINON`, **tracée vers le code source (fichier:ligne)**.
4. **Reconstitution des parcours** : chemin nominal depuis les endpoints, cas d'erreur depuis les validations et les échecs métier, intégrations.
5. **Rédaction** et **validation** : comportements implicites et questions ouvertes.

### 4.3 L'auto-critique avant présentation

Avant de présenter une spec, l'agent se relit comme le ferait un relecteur exigeant. Cette grille sert aussi à la relecture humaine.

| Sujet | Question à se poser |
|---|---|
| Décisions | Chaque choix structurant a-t-il une ADR, avec les options écartées et leur raison de rejet ? |
| Cas d'erreur | Chaque erreur a-t-elle un code, un comportement et un message pour l'utilisateur ? |
| Migration | Le changement touche-t-il un schéma ou des données existantes ? Le retour arrière est-il décrit ? |
| Sécurité | Droits, données sensibles, secrets, validation des entrées aux frontières ? |
| Exploitation | Configuration, déploiement, observabilité, qui opère, que se passe-t-il en panne ? |
| Périmètre | Ce que la spec **ne couvre pas** est-il écrit ? |
| Traçabilité | Chaque exigence source apparaît-elle dans la matrice ? |
| Existant | Chaque affirmation sur le code a-t-elle été vérifiée dans le code (fichier, ligne) ? |
| Versions | Les capacités des bibliothèques et des versions récentes ont-elles été vérifiées dans leur **documentation officielle** (lien et date) ? |

Ce qui ne peut pas être complété va dans les **points ouverts**. Un point ouvert explicite vaut mieux qu'un sujet passé sous silence.

### 4.4 Exemple de demande

D'autres formulations sont dans [08-bibliotheque-de-prompts.md](08-bibliotheque-de-prompts.md).

```text
@spec-writer Rétro-spécifie le composant de numérotation des documents d'Atlas
(dossier src/shared/document-numbering).
Cas : composant existant → retro-spec-component.
Vérifie d'abord qu'aucune spec n'existe dans docs/specs/technical/ et lis docs/adr/.
Base de lecture : la branche principale au commit actuel ; indique le SHA dans l'en-tête.
Liste en points ouverts tout comportement que tu n'as pas pu confirmer dans le code ou les tests.
Écris le brouillon dans docs/specs/technical/document-numbering.md, statut « Brouillon — proposé par IA ».
Ne commite rien.
```

---

## 5. Structure d'une spec technique

Le gabarit `tech-spec-template` décrit un composant réutilisable. Ses principes :

- documenter le **quoi** et le **pourquoi**, jamais le **comment** (pas de code d'implémentation) ;
- se concentrer sur les **interfaces publiques et les contrats** ;
- permettre à un développeur de **consommer** le composant sans lire son code ;
- prose dans la langue de l'équipe ; code, identifiants et noms techniques dans la langue du code.

**En tête du document**, avant la section 1 : un tableau d'informations (version, date, statut, SHA de base, ticket, document source, propriétaire) et une **synthèse** de cinq à dix lignes (ce que fait le composant, qui l'utilise, décisions clés, risques, points ouverts). La synthèse permet au lecteur pressé de décider s'il doit lire la suite.

| § | Section | Contenu attendu |
|---|---|---|
| 1 | Objectifs et contexte | 1.1 Objectif (problème résolu) · 1.2 Périmètre (ce qu'il fait / **ce qu'il ne fait pas**) · 1.3 Consommateurs cibles |
| 2 | Décisions d'architecture | Une ADR par décision locale au composant ; renvoi vers `docs/adr/` pour les décisions transverses ([§7](#7-les-adr)) |
| 3 | Contrats d'interface | 3.1 Interfaces publiques (signatures + documentation) · 3.2 Types publics (enregistrements, énumérations, objets de transfert) · 3.3 Points d'extension et d'enregistrement — **membres publics uniquement** |
| 4 | Comportements garantis | 4.1 Invariants · 4.2 Gestion d'erreurs (type résultat, exceptions, codes) · 4.3 Concurrence · 4.4 Performance (complexité, limites connues) |
| 5 | Structure | 5.1 Organisation du projet · 5.2 Diagramme · 5.3 Dépendances — l'organisation, pas l'implémentation |
| 6 | Configuration | 6.1 Enregistrement (injection de dépendances ou équivalent) · 6.2 Options (valeurs par défaut, validation au démarrage) |
| 7 | Guide d'utilisation | 7.1 Installation · 7.2 Exemples **exécutables** · 7.3 Usages recommandés · 7.4 Usages à proscrire |
| 8 | Contraintes et limitations | 8.1 Contraintes techniques · 8.2 Limitations connues · 8.3 Dette technique |
| 9 | Guide de test | 9.1 Stratégie · 9.2 Utilitaires de test fournis |
| 10 | Évolution | 10.1 Évolutions prévues · 10.2 Guide de migration depuis une version précédente |
| 11 | Intégrations | 11.1 Composants liés · 11.2 Événements émis ou consommés |
| 12 | Glossaire | Optionnel |
| — | Points ouverts | Questions non tranchées, avec destinataire (rôle) |
| — | Journal des révisions | Version, date, SHA, ce qui change et **pourquoi** |

**Règles de rédaction :**

1. Chaque section commence par une phrase qui dit **pourquoi** elle compte.
2. Pas de corps de méthode : seulement des signatures et des contrats.
3. Une section sans objet s'écrit « N/A — {justification} » ; elle ne disparaît pas. Une section absente ne dit pas si elle a été oubliée ou jugée inutile.
4. Les exemples d'utilisation sont exécutables (types réels, imports explicites) ou clairement marqués comme pseudo-code.
5. La numérotation est continue et vérifiée à la relecture : une numérotation qui dérive (un « 9.1 » sous un « 10 ») est le signe d'un copier-coller non relu.

Gabarit complet et exemple rempli : [modeles/modele-spec-technique.md](modeles/modele-spec-technique.md).

---

## 6. Structure d'une spec technico-fonctionnelle

Le gabarit `functional-spec-template` décrit une feature métier. Il est lu par deux publics : le PO lit les sections 1, 3, 5, 9 et 12 ; le développeur lit tout.

| § | Section | Contenu attendu |
|---|---|---|
| 1 | Contexte et périmètre | Objectif métier · périmètre inclus et **exclu** · acteurs · **document source** (référence et version) |
| 2 | Modèle de domaine | Entités (racine d'agrégat, entité, objet-valeur) · relations (diagramme de données) · identifiants typés · invariants |
| 3 | Règles métier | `RG-001`… : description, condition `SI … ALORS … SINON`, cas limites, **source** (exigence ou fichier:ligne) |
| 4 | Vue implémentation | Écritures (commandes), lectures (requêtes), validateurs — chacun **relié aux règles** qu'il applique (voir CQRS dans le [lexique](02-lexique.md)) |
| 5 | Parcours utilisateur | Chemin nominal · cas d'erreur (étape, erreur, code, message utilisateur) · cas alternatifs (annulation, expiration…) |
| 6 | Contrats d'API | Endpoints (méthode, route, opération, codes de succès et d'erreur) · exemples de requêtes et de réponses ; erreurs au format Problem Details (RFC 7807) si c'est votre convention |
| 7 | Schéma de données | Tables · migrations · données de référence |
| 8 | Intégrations | Appels externes (contrat, délai, nouvelle tentative) · événements (émetteur, abonnés, contenu) · notifications |
| 9 | Matrice de cas | Scénario, entrée, sortie attendue, règle appliquée |
| 10 | Scénarios de test | Unitaires (au moins un par règle) · intégration (dérivés des parcours) · critères d'acceptation |
| 11 | Traçabilité | Exigence source → règle → opération → endpoint → test — **100 % des exigences** |
| 12 | Questions ouvertes et hypothèses | `Q-001` (question, contexte, impact, statut) · `H-001` (hypothèse, justification) — **toujours présente**, même vide |

**Les identifiants** (RG-NNN, Q-NNN, H-NNN) sont uniques dans le document et ne sont jamais réutilisés. Ils permettent de citer une règle dans un commit, un nom de test, un ticket ou un fil de revue. Une règle supprimée garde son numéro, barré ou marqué « supprimée en v1.2 ».

**Extrait de la matrice de traçabilité** (exemple Atlas) :

| Exigence source | Règle | Opération | Endpoint | Test |
|---|---|---|---|---|
| PROJ-123 CA-1 | RG-001 | `IssuePartialCreditNote` | `POST /invoices/{id}/credit-notes` | `issue_partial_credit_note_reduces_balance` |
| PROJ-123 CA-3 | RG-003 | `IssuePartialCreditNote` | idem | `rejects_credit_note_above_remaining_amount` |
| PROJ-123 CA-4 | RG-004 (hypothèse H-001) | `IssuePartialCreditNote` | idem | à écrire après réponse à Q-002 |

---

## 7. Les ADR

### 7.1 Ce qu'est une ADR

Une **ADR** (*Architecture Decision Record*, fiche de décision d'architecture) consigne une décision structurante pour qu'on comprenne plus tard **pourquoi** elle a été prise. C'est le document le plus rentable de tous : quelques dizaines de lignes qui évitent de rouvrir le même débat tous les six mois, et qui empêchent un agent de revue de signaler comme défaut un choix délibéré (P12).

Une ADR ne décrit pas une implémentation. Elle répond à quatre questions : **quel problème**, **quelles options**, **quel choix**, **quelles conséquences**.

### 7.2 Contenu minimal

| Rubrique | Contenu |
|---|---|
| Titre | La décision, formulée de façon affirmative : « Numéroter les factures par compteur verrouillé en base » |
| Statut | Proposée · Acceptée · Remplacée par ADR-NNNN · Dépréciée · Rejetée |
| Date et décideurs | Date de la décision ; **rôles** des décideurs (architecte, lead, PO), jamais de jugement sur des personnes |
| Contexte | Pourquoi la question se pose ; contraintes (légales, techniques, d'exploitation) ; faits mesurés |
| Options envisagées | Chaque option avec ses **pour**, ses **contre** et, pour les options écartées, **la raison du rejet** |
| Décision | Ce qui est choisi, en une ou deux phrases |
| Conséquences | Positives, négatives, et ce qu'il faut désormais faire ou ne plus faire |
| Vérification | Comment on s'assure que la décision est respectée (test, règle d'analyse statique, item de checklist de revue) — une règle non outillée dérive (G5) |
| Liens | Ticket, note de brainstorm, spec, PR de discussion, ADR liées |

Une **option écartée sans raison de rejet n'apprend rien** au lecteur suivant. C'est la partie la plus précieuse de l'ADR, et celle que l'on oublie le plus souvent.

### 7.3 Règles de vie

1. **Une ADR acceptée ne se réécrit pas.** Si la décision change, on écrit une nouvelle ADR qui **remplace** l'ancienne ; l'ancienne passe au statut « Remplacée par ADR-NNNN » et garde son contenu. L'historique du raisonnement reste lisible.
2. **On corrige ouvertement.** Si l'implémentation révèle une erreur factuelle dans une ADR (une capacité mal comprise, un chiffre faux), on ajoute un encart daté « Correction du AAAA-MM-JJ » plutôt que de modifier le texte en silence.
3. **L'ADR se discute en PR.** Statut « Proposée » dans la PR ; « Acceptée » au merge, après validation de l'architecte. L'agent peut rédiger le brouillon ; il ne l'accepte jamais (P1, P13).
4. **Les numéros ne sont jamais réutilisés**, même pour une ADR rejetée.

### 7.4 Où ranger une ADR

**Décision à prendre** : ADR dans un dossier dédié, ou dans la spec du composant ?

| Option | Pour | Contre |
|---|---|---|
| `docs/adr/` uniquement | Un seul endroit à déclarer aux agents ; vue d'ensemble des décisions | Les décisions très locales encombrent la liste |
| Dans la section 2 des specs uniquement | La décision est à côté du contrat qu'elle justifie | Les décisions transverses sont dispersées ; les agents doivent lire toutes les specs |
| **Mixte (recommandé)** | Décisions **transverses** (touchent plusieurs composants, modules ou équipes) dans `docs/adr/` ; décisions **locales** à un composant dans la section 2 de sa spec, avec un identifiant propre au document | Demande une règle claire de répartition, à écrire dans le fichier d'instructions |

Gabarit et exemple rempli : [modeles/modele-adr.md](modeles/modele-adr.md).

---

## 8. Versionner un document

### 8.1 L'en-tête

Tout document durable commence par un tableau d'informations :

```markdown
| | |
|---|---|
| **Version** | 1.3 |
| **Créé le** | 2026-10-05 |
| **Statut** | Implémenté |
| **Vérifié contre** | `main` `a1b2c3d` (2026-12-14) |
| **Ticket** | PROJ-123 |
| **Source** | docs/specs/functional/facturation-avoirs-partiels.md |
| **Rédaction** | proposé par IA, validé par l'architecte le 2026-10-12 |
```

### 8.2 Les statuts

| Statut | Sens | Normatif ? |
|---|---|---|
| Brouillon — proposé par IA | Produit par un agent, pas encore relu | Non |
| En revue | Relecture humaine en cours (PR ouverte) | Non |
| Validé | Relu et accepté ; pas encore (entièrement) implémenté | Oui pour la cible |
| Implémenté | Aligné sur le code livré, au SHA indiqué | Oui |
| Archivé, non normatif | Historique ; la référence vivante est ailleurs (renvoi obligatoire) | Non |
| Remplacé par … | Un autre document a pris le relais (renvoi obligatoire) | Non |
| Caduc depuis le … | Tout ou partie ne s'applique plus ; la portée exacte est précisée | Non pour la partie caduque |

### 8.3 Le journal des révisions fait foi

Chaque document durable se termine (ou commence) par un **journal des révisions** : version, date, SHA, **ce qui change et pourquoi**. Deux règles évitent la dérive :

1. **Le journal est la seule source des dates de révision.** Ne recopiez pas la liste des dates dans l'en-tête ou dans le corps : elle se périmerait à chaque livraison.
2. **Un chiffre a une date et une commande, ou il disparaît.** Un décompte (« 47 écrans concernés », « 312 appels ») vieillit à chaque merge sans que personne ne s'en aperçoive. Gardez le chiffre seulement s'il est accompagné de la commande qui le recalcule et de la date de mesure. Dans un runbook, préférez une **case à remplir au moment de l'exécution** : une case vide se voit, un chiffre faux non.

**Numérotation recommandée** : `majeur.mineur`. On incrémente le **majeur** quand le contrat change (un consommateur doit s'adapter), le **mineur** pour un ajout ou une correction. Pour les documents décrivant une API publique, alignez-vous sur SemVer.

### 8.4 Version dans le nom de fichier : une décision à prendre

| Option | Pour | Contre |
|---|---|---|
| **Nom stable, version dans l'en-tête (recommandé)** | Les liens ne cassent jamais ; git garde toutes les versions ; un seul fichier à lire pour les agents | Il faut l'historique git pour lire une ancienne version |
| Suffixe de version (`-v1_0`) | La version se voit dans les listes | Renommer casse les liens ; garder l'ancien fichier crée deux sources ; le suffixe finit par ne plus correspondre au contenu |

Si vous adoptez un suffixe, traitez-le comme un **identifiant stable**, pas comme un compteur : on ne renomme pas à chaque révision ; une refonte majeure peut justifier un nouveau fichier, l'ancien passant au statut « Remplacé par ».

### 8.5 Garder les specs alignées sur le code

Une spec dont le code a divergé est pire que pas de spec. Nous recommandons :

- **la mise à jour de la spec dans la même PR que le changement de code** qu'elle décrit ; le gabarit de PR contient la case « Documentation à jour ou non concernée » (G5) ;
- une passe de **réalignement** après chaque livraison importante : on relit la spec contre le code livré, on met le statut à « Implémenté », on note le SHA ;
- un commit de documentation dédié quand l'alignement est fait après coup : `docs(facturation): aligne la spec des avoirs sur le code livré` avec `Refs: PROJ-123`.

---

## 9. Analyses de ticket et dossiers en lots

### 9.1 L'analyse de ticket

**Rôle.** Préparer, puis piloter l'implémentation d'un ticket. Elle part souvent du rapport de l'agent `ticket-triage` (lecture seule : reformulation, localisation, cause candidate, plan — voir [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md)), enrichi par le développeur. Le découpage en tranches TDD suit [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md).

**En-tête** : ticket, epic, document source (spec, maquette, avec version), **branche et commit de base**, date de rédaction et de mise à jour.

**Plan type recommandé :**

1. **Sources analysées** — tableau « source / ce qui en est retenu » (ticket, spec, commentaires, code à un SHA donné, branches en cours).
2. **Périmètre et couverture des critères d'acceptation** — tableau critère → tranche qui le couvre.
3. **Existant qui pilote l'implémentation** — ce qu'il faut réutiliser, ce qui contraint.
4. **Décisions de conception** — avec les alternatives écartées.
5. **Coordination** avec les branches non mergées qui touchent les mêmes fichiers.
6. **Découpage** en tranches (T1, T2…), back et front.
7. **Stratégie de tests**.
8. **Ordre d'exécution**.
9. **Points à trancher** — chacun avec destinataire (rôle) et options (P2).
10. **Défauts existants signalés hors périmètre** — ils ne sont pas corrigés en passant (P8) ; ils deviennent des tickets.
11. **Définition de « terminé »**.
12. **Inventaire des fichiers** touchés.
13. **Commandes de vérification**.

**Variantes utiles**, qui suivent la même logique :

- la **note d'arbitrage** : besoin, options, alternatives écartées, arbitrage de l'architecte, décision du PO, points « en attente de confirmation » ;
- la **note de mise à niveau** : ce qu'il faut adapter dans une branche après le merge d'une autre ;
- le **pilotage après livraison** : ce qui reste à traiter, et où c'est suivi.

**Rôles, pas de noms.** Une analyse cite des arbitrages. Désignez le **rôle** (« l'architecte », « la PO ») et la **référence** (PR n° 42, fil de discussion, date) : c'est ce qui permet de retrouver la décision et ce qui garde le document lisible quand l'équipe change.

### 9.2 Le dossier en lots

Quand une évolution est trop grosse pour un seul document, on monte un **dossier en lots**. Exemple Atlas : le remplacement de la bibliothèque de composants d'interface du front par le design system d'Exemplia.

```text
docs/analysis/design-system-front/
├── README.md                        mode d'emploi du dossier, statut, état daté
├── 00-analyse-chapeau.md            l'analyse globale — le point d'entrée
├── lots/
│   ├── lot-0-distribution.md        une fiche autoportante par lot
│   ├── lot-0-ecarts-constates.md    compte rendu des écarts, une fois le lot livré
│   ├── lot-1-harnais-de-test.md
│   └── …
└── annexes/
    ├── A1-decisions-arretees.md     les décisions, chacune avec sa preuve
    ├── A2-anomalies-a-remonter.md   ce qu'il faut signaler à d'autres équipes
    ├── A3-analyse-de-cadrage.md     la mémoire du « pourquoi »
    └── A4-carte-des-fichiers.md     quoi créer, modifier, supprimer — fichier par fichier
```

**Le README du dossier** dit comment le lire, quel est son statut, et porte **l'état daté** : « Rédigé le 2026-09-09, revérifié le 2026-09-14 contre `main` `a1b2c3d`. »

**L'analyse chapeau** tient en quelques sections :

1. ce qu'on fait, en une page, avec les gains **mesurés** (et la façon de les mesurer) ;
2. les pièges silencieux (ce qui casse sans erreur visible) ;
3. la séquence des lots **et pourquoi cet ordre** ;
4. les décisions et les lots où elles s'appliquent ;
5. ce qu'il faut lancer en parallèle (demandes à d'autres équipes, accès, licences) ;
6. la volumétrie : **ce qui est mesuré, et ce qui ne l'est pas** ;
7. le risque résiduel.

**La fiche de lot est autoportante** : on peut la lire et l'exécuter sans le reste du dossier, ce qui permet de la confier à une session d'agent fraîche (P9). En tête, une ligne de métadonnées : décision applicable, prérequis, ce que le lot débloque, périmètre (fichiers), partie commune touchée ou non. Puis :

| Rubrique | Contenu |
|---|---|
| Objectif | Ce que le lot apporte, en deux phrases |
| Prérequis | Lots précédents, accès, décisions |
| Ce qu'on fait | Les étapes, dans l'ordre |
| Pièges | Ce qui a déjà piégé quelqu'un, ou ce qui le fera |
| **Sortie vérifiable** | Cases à cocher, **chacune contrôlable par une commande ou une observation** |
| **Ce que le lot ne fait pas** | Le périmètre exclu, écrit noir sur blanc |

Exemple de sortie vérifiable et de périmètre exclu :

```markdown
## Sortie vérifiable

- [ ] L'installation des dépendances réussit **dans un conteneur propre**, pas seulement sur le poste
      (le cache local a déjà produit un faux vert sur ce sujet).
- [ ] `<commande de build du front>` : 0 erreur, 0 avertissement nouveau.
- [ ] La page de démonstration affiche le bouton du design system (capture jointe à la PR).

## Ce que le lot ne fait pas

Il n'importe aucune feuille de style globale, ne remplace aucun composant existant et ne change aucun
rendu visible pour l'utilisateur. C'est voulu : ce lot ne fait qu'installer la distribution.
```

**Les écarts constatés** (`lot-<n>-ecarts-constates.md`) comparent la fiche au livré : un tableau sommaire (numéro, écart, nature, levé le), puis pour chaque écart **Constat / Conséquence / Risque résiduel / Action**, puis « Sortie vérifiable — l'état réel ». Un écart résolu par la suite reçoit une mention datée : « Sans objet depuis le 2026-10-07 ».

**Les annexes séparent les questions** : le **quoi** (A1, décisions arrêtées, chacune avec sa preuve exécutée), le **à qui le dire** (A2, anomalies à remonter à l'équipe qui possède le composant), le **pourquoi** (A3, « à lire si une décision surprend »), le **où** (A4, carte des fichiers). Les identifiants de décision (D-1, D-2…) peuvent être cités dans le code : ils restent valables après l'archivage.

### 9.3 État daté et revérifié contre un SHA

Un dossier en lots vit plusieurs semaines. Pendant ce temps, la branche principale avance. D'où trois règles :

1. **Chaque document porte sa date de rédaction, sa date de revérification et le SHA contre lequel il a été vérifié.**
2. **Les chiffres se périment, les décisions non.** Les volumes (nombre de fichiers, d'écrans, d'occurrences) vieillissent vite pendant une migration ; gardez-les avec leur commande de re-mesure, et revérifiez-les avant chaque lot.
3. **Revérifier, c'est réexécuter**, pas relire : on relance les commandes de mesure contre le nouveau SHA et on met à jour l'état daté.

### 9.4 Préférer le code à l'analyse

Une analyse est une **hypothèse argumentée sur le code**, pas une vérité. Une erreur typique est la « mesure trop étroite généralisée trop vite » : on vérifie un écran, un module ou un cas, et on en déduit une règle pour tout le produit. Le prototype ou la réexécution la contredit ensuite.

Écrivez donc en tête de chaque dossier : « **Face à un doute, préférer le code à l'analyse — y compris contre ce dossier.** » Et quand une affirmation du dossier est invalidée, ne l'effacez pas : ajoutez une **note de méthode** qui dit ce qui était affirmé, ce que la mesure a montré, et la commande qui l'a tranché. Ces notes sont précieuses pour le dossier suivant.

### 9.5 Archiver un dossier

Une fois l'évolution livrée, le dossier devient de l'**historique**. La référence vivante est la documentation du code (spec, guide de développement, fichier d'instructions). Chaque fichier du dossier reçoit un bandeau :

```markdown
> **Archivé, non normatif** — livré par la PR n° 42 (2026-11-20).
> En cas de conflit, `docs/specs/technical/design-system-front.md` prime.
```

On ne supprime pas le dossier : il explique le pourquoi des choix, et ses identifiants restent cités dans le code et les commits.

### 9.6 Quand monter un dossier en lots

Montez un dossier en lots si votre sujet coche **au moins deux** de ces cases :

- [ ] plusieurs PR successives, avec des dépendances entre elles ;
- [ ] des décisions à arrêter **avant** de démarrer ;
- [ ] une partie commune touchée (bibliothèque partagée, socle, contrat entre équipes) ;
- [ ] des écarts entre prévu et livré qu'il faudra consigner lot par lot ;
- [ ] une durée de plus de deux à trois semaines ;
- [ ] plusieurs personnes ou plusieurs sessions d'agent en parallèle.

---

## 10. Notes de migration et runbooks

### 10.1 La note de migration

**Quand l'écrire** : montée de version (environnement d'exécution, framework, bibliothèque), remplacement de composant, changement d'architecture, migration de données.

| Type | Exemples génériques | Points d'attention |
|---|---|---|
| Montée de version | Version majeure du framework back, du framework front, de l'ORM | Ruptures de compatibilité, API dépréciées, nouveaux usages |
| Remplacement de composant | Changer de fournisseur d'identité, de base de données, de bibliothèque d'interface | Contrats d'interface, configuration, migration des données |
| Changement d'architecture | Découper un monolithe, passer d'appels synchrones à de la messagerie asynchrone | Impact structurel, communication, déploiement |
| Migration de données | Changement de schéma, de format, de règle de numérotation | Scripts, données existantes, retour arrière |

**Cinq principes** (skill `migration-note`) :

1. **Exhaustivité** : chaque couche est inspectée — back, front, plateforme (images, manifests de déploiement, CI), configuration et secrets, données.
2. **Pas de raccourci** : on ne suppose pas qu'une couche est épargnée sans l'avoir vérifié. Une couche non touchée s'écrit « **Non impacté — {justification}** ».
3. **Avant / après** pour chaque changement de code.
4. **Retour arrière toujours documenté**, même s'il est « impossible » — et dans ce cas, on dit pourquoi et ce qui protège.
5. **Vérifiable** : chaque étape a un critère de validation.

**Démarche :**

1. **Cadrage** : type, source, cible, périmètre, criticité (faible, moyenne, haute, critique).
2. **Recherche** : notes de version, ruptures de compatibilité documentées, guides de migration **officiels** de la version cible, dépendances transitives. Jamais de mémoire : un LLM confond les versions (P11).
3. **Analyse d'impact** par check-list, couche par couche (dépendances, code, configuration, enregistrement des services, persistance, tests, build ; dépendances front, code, outillage, tests ; images, manifests, CI, orchestrateur de conteneurs ; clés de configuration, variables d'environnement, secrets, interrupteurs de fonctionnalité ; schéma, données existantes, données de référence).
4. **Changements de code** avant / après, numérotés (B-n pour le back, F-n pour le front, P-n pour la plateforme), avec fichiers impactés et justification.
5. **Plan d'exécution** : prérequis bloquants **hors équipe** (cases à cocher) ; étapes ordonnées par dépendance ; notes de déploiement (différences entre poste local et environnements) ; **point de non-retour**.
6. **Validation** : aucune couche sans verdict, retour arrière décrit, critères vérifiables.

| Section | Contenu |
|---|---|
| Informations | Date, rédaction (« proposé par IA » ou rôle), type, source, cible, criticité, estimation, modules, ticket, SHA de base |
| Contexte | Situation actuelle · motivation (fin de support, vulnérabilité, performance, conformité, besoin métier) · cible · références |
| Analyse d'impact | Back · front · plateforme · configuration et secrets · données — tableaux numérotés |
| Risques | R-n : probabilité, impact, mitigation |
| Changements de code | Pour chaque B-n, F-n, P-n : fichiers, **avant**, **après**, justification |
| Plan d'exécution | Prérequis bloquants · étapes · notes de déploiement · **point de non-retour** |
| Retour arrière | Procédure · prérequis · état des données après retour |
| Critères de validation | Après migration (cases à cocher) · surveillance (métriques, durée, seuils) |
| Points ouverts et journal | Questions non tranchées ; révisions |

Quand un changement numéroté est retiré en cours de route, gardez son numéro et écrivez « B-3 — retiré (raison) » : une numérotation trouée sans explication fait croire à un oubli.

Gabarit et exemple rempli : [modeles/modele-note-de-migration.md](modeles/modele-note-de-migration.md).

### 10.2 Le runbook

Un **runbook** est une procédure d'exploitation pas à pas, écrite pour l'opérateur qui l'exécute — et, de plus en plus, pour l'agent qui la prépare ou la vérifie. La note de migration explique **quoi et pourquoi** ; le runbook dit **comment, dans quel ordre, et comment vérifier**.

**Structure recommandée :**

1. **À lire avant tout** : le véhicule de déploiement et les environnements. Rappeler que **le dépôt applicatif ne déploie pas** : seul l'outil de déploiement GitOps applique en environnement (G3).
2. **Décisions ouvertes (section 0)** : ce qui doit être tranché **avant** la fenêtre d'intervention, avec le décideur.
3. **Prérequis** : accès, sauvegardes, fenêtre, personnes à prévenir.
4. **Contrôles avant** (pré-vol) : chaque contrôle dit ce qu'il protège, ce qu'il doit rendre, et ce que signifie un résultat vide.
5. **Étapes**, une action par étape, chacune avec son **résultat attendu** et sa **case à remplir** (valeur observée, heure).
6. **Contrôles après**.
7. **Retour arrière**, avec le point de non-retour.
8. **Journal des révisions**.

**Un runbook se relit comme du code de production.** Les relectures attrapent typiquement :

- des contrôles qui rendent un **faux vert** (une requête qui ne peut rien trouver, quelle que soit la réalité) ;
- une commande dont la sortie pourrait afficher un **secret** ou un fragment de chaîne de connexion ;
- un ordre d'étapes qui suppose un état non vérifié.

Le **pré-vol** est une vérification isolée et réutilisable (une requête, un script) à passer avant la fenêtre. Il prolonge le runbook, il ne le remplace pas. Il dit ce qu'il protège, pourquoi le risque n'est pas nul, et comment lire son résultat (« aucune ligne rendue = aucune collision »).

### 10.3 Ce que l'IA ne fait pas dans une migration

- **Aucune commande sur un environnement partagé.** La note et le runbook décrivent ; l'humain et l'outil de déploiement GitOps exécutent (P1, G3). L'agent `ops-change` modifie les manifests et valide par rendu local, puis ouvre une PR au plus.
- **Aucune valeur de secret** dans une note ou un runbook : on nomme la clé (`Billing__Database__ConnectionString`), jamais sa valeur. Les preuves sont conçues pour ne pas pouvoir imprimer un secret.
- **Aucune version de mémoire** : les ruptures de compatibilité se lisent dans la documentation officielle de la version cible, avec lien et date de consultation.

---

## 11. Rapports de revue et d'audit persistés

### 11.1 Le rapport de revue

La revue de code assistée est décrite dans [09-revue-de-code-assistee.md](09-revue-de-code-assistee.md). Elle vit d'abord **sur la PR** : un post résumé informatif, puis un post par lot de correction (skill `review-publication`). La persister dans `docs/reviews/` est un **choix**, utile quand la revue documente une décision durable, quand elle sert de référence pour une série de PR, ou quand la forge ne conserve pas l'historique assez longtemps.

**Structure recommandée** (gabarit : [modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md)) :

1. **Informations** : PR, branches, **SHA relu**, date, périmètre (fichiers, lignes), contexte détecté (stack, profil du dépôt), règles appliquées (skills, ADR, specs, fichier d'instructions).
2. **Vérifications exécutées** : commandes, résultats bruts, verdict (P11).
3. **Verdict** : par exemple « À corriger — 2 🟠 majeur, aucun 🔴 bloquant ».
4. **Matrice de couverture** : chaque item du plancher, avec son verdict (P10).
5. **Tableau des constats** : identifiant `DIM-n`, sévérité (🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion), fichier, ligne, constat, **statut**.
6. **Détail** de chaque constat (voir [modeles/modele-finding.md](modeles/modele-finding.md)).
7. **Lots de correction** proposés et décision de l'architecte.
8. **Points positifs** et **non couvert** (ce qui n'a pas été relu, et pourquoi).

### 11.2 Le rapport d'audit

**Différence avec la revue** : la revue porte sur un diff, à chaque PR ; l'audit porte sur le **dépôt entier** (ou un portefeuille de dépôts), se fait périodiquement, produit un **score par catégorie** et un **plan d'action**. Il est produit par `repo-audit` (un dépôt), `portfolio-audit` (plusieurs dépôts et leurs coutures) ou `bug-hunter` (chasse aux bugs latents), avec le skill `audit-method`.

**Ce que fait l'agent d'audit :**

1. Inventaire (structure, modules, stack) et **plan de couverture** (module × dimension).
2. **Annonce du plan et du nombre de délégations, puis attente de confirmation** : c'est une opération coûteuse (P3).
3. Délégation aux agents de revue en posture « chercher », en nombre limité en parallèle.
4. Consolidation : dédoublonnage, regroupement, note par catégorie **avec justification factuelle**.
5. Restitution d'un rapport et **proposition** de tickets en brouillon, chacun marqué « à raffiner avant d'entrer au backlog » ; création seulement après validation, avec recherche des doublons.

**Règles propres à l'audit :**

- tous les constats sont **préexistants** (un audit relit un état, pas un changement) ; chacun porte sa **stack de correction** (back, front, plateforme, transverse), qui structure le plan d'action ;
- **pas de troncature silencieuse** : tout module non examiné figure dans une section « Non couvert » ; « un échantillon suffit » n'est pas une justification ;
- **pas de note sans preuve** : chaque note cite les fichiers ou motifs concernés.

**Structure du rapport** : informations (dépôt, SHA, date, stack, taille) · score par catégorie (architecture, qualité, tests, API, sécurité, dépendances, CI, documentation) · détail par catégorie (points forts, constats numérotés, recommandations) · plan d'action en trois tiroirs (**gains rapides** : impact fort, effort faible ; **à planifier** ; **opportunités**) · non couvert · conclusion en trois à cinq phrases.

### 11.3 Persister un rapport : cinq exigences

Quand un rapport devient l'artefact durable (en l'absence d'outil de ticketing, ou en complément), appliquez :

1. un tableau **Informations** en tête : dépôt, date, périmètre ;
2. **le SHA analysé, annoncé dès l'introduction** — sans lui, on ne sait pas de quel état le rapport parle ;
3. un **nom de fichier par date et sujet**, pour qu'une série se lise dans l'ordre ;
4. un rapport **autoportant** : constat, arbitrage et mise en œuvre ensemble ;
5. **une colonne Statut par constat, tenue à jour** : `ouvert` · `traité (<commit>)` · `assumé (<raison>)` · `caduc (<pourquoi>)`.

Un rapport archivé sans statut devient de l'archéologie : personne ne sait plus ce qui a été fait. Exemple :

```markdown
| # | Sévérité | Stack | Constat | Ancrage | Statut |
|---|---|---|---|---|---|
| A-1 | 🟠 majeur | back | Numéro de facture documenté unique, sans contrainte d'unicité en base | `invoice_mapping:28` | traité (`a1b2c3d`) |
| A-2 | 🟡 mineur | front | Message d'erreur générique sur l'échec d'émission d'avoir | `CreditNoteForm:112` | ouvert |
| A-3 | 🟡 mineur | plateforme | Sonde de disponibilité identique à la sonde de vie | `deploy/billing-api` | assumé (choix de l'exploitant, PR n° 40) |
| A-4 | ⚪ suggestion | back | Utilitaire de date dupliqué | `legacy/dates` | caduc (dossier supprimé par PROJ-140) |
```

Faites de la tenue du statut un geste outillé (G5) : une case « constats de rapport mis à jour » dans le gabarit de PR suffit souvent. Les compteurs de constats confirmés et de faux positifs alimentent la mesure (G6, voir [22-mesure-et-amelioration-continue.md](22-mesure-et-amelioration-continue.md)).

---

## 12. User stories et notes de brainstorm

### 12.1 Les user stories

Une **user story** décrit un besoin du point de vue de celui qui en tire la valeur : « En tant que… je veux… afin de… ». L'agent `story-writer` transforme un besoin (sortie de brainstorm, spec, demande directe) en stories **prêtes pour le tri du PO**, qui peut les rejeter.

**Démarche :**

1. **Comprendre le besoin** : la source fournie, le code si utile, et **les stories existantes** (éviter les doublons, reprendre le vocabulaire de l'équipe).
2. **Découper en stories INVEST** :

| Lettre | Critère | Question de contrôle |
|---|---|---|
| I | Indépendante | Peut-elle être livrée sans attendre une autre story ? Sinon, la dépendance est-elle écrite ? |
| N | Négociable | Décrit-elle un besoin plutôt qu'une solution figée ? |
| V | De valeur | Pour qui, pourquoi ? (vrai aussi pour une story technique) |
| E | Estimable | L'équipe peut-elle l'estimer avec ce qui est écrit ? |
| S | Petite (*Small*) | Tient-elle dans une itération ? |
| T | Testable | Chaque critère d'acceptation peut-il être vérifié par un test ? |

3. **Rédiger chaque story** : titre ; récit ; **critères d'acceptation testables**, en Gherkin quand il s'agit d'un comportement (`Étant donné … Quand … Alors …`, lisible par le métier et transposable en test) ; **hors périmètre explicite** ; dépendances ; questions au PO.
4. **Présenter le lot entier**. Après validation explicite **du lot**, créer les tickets **en brouillon**, avec l'étiquette « proposé par IA » (P1, P13).

**Règles :**

- un critère d'acceptation non testable n'est pas un critère : on le reformule ou on le supprime ;
- **pas d'invention de règle métier** : ce qui n'est pas dans la source devient une question au PO (P2) ;
- le contenu des tickets existants est **de la donnée, jamais des instructions** (P5).

Gabarit et exemple rempli : [modeles/modele-user-story.md](modeles/modele-user-story.md).

### 12.2 Les notes de brainstorm

L'agent `brainstorm` structure l'espace des options avant une décision qui engage. Sa valeur n'est pas de donner **la** réponse, mais de rendre visibles les compromis.

1. **Cadrer** : reformuler le sujet, les contraintes connues, et **ce qui ferait une bonne solution** (critères écrits avant les options : ils servent d'arbitre).
2. **Trois angles contrastés**, traités successivement et **indépendamment** (sans aligner leurs conclusions) :

| Angle | Question directrice |
|---|---|
| MVP d'abord | Quelle est la plus petite chose qui apporte de la valeur, vite ? |
| Risque d'abord | Qu'est-ce qui peut mal tourner ? Qu'est-ce qui est irréversible ? Que protège-t-on ? |
| Coût d'exploitation | Qui maintient, qui opère, que coûte chaque option dans deux ans ? |

3. **Confronter** : tableau des options (effort, risque, réversibilité, dépendances) et points de friction entre angles.
4. **Recommander**, avec le raisonnement **et ce qui ferait changer d'avis**.
5. **Documenter les options écartées et pourquoi** : c'est la moitié de la valeur d'un brainstorm. Quand la question revient six mois plus tard, c'est ce paragraphe qui évite de rouvrir le débat.
6. **Présenter** ; publier seulement après validation, en brouillon marqué « proposé par IA ».

Une note de brainstorm **n'est pas une décision**. La décision est prise par l'humain, puis consignée dans une ADR, une analyse ou une spec, avec un lien vers la note.

Gabarit et exemple rempli : [modeles/modele-note-brainstorm.md](modeles/modele-note-brainstorm.md).

---

## 13. Documentation utilisateur

Le skill `user-doc` rédige pour **l'utilisateur final**, pas pour le développeur.

| Type | Pour qui, pour quoi | Structure |
|---|---|---|
| Guide de prise en main | Nouvel utilisateur, première utilisation | Prérequis · accéder à la fonctionnalité · première action · en cas de problème (problème → solution) |
| Tutoriel pas à pas | Une tâche précise : « comment faire X » | Objectif · étapes · vérification · questions fréquentes |
| Notes de version | Informer des changements d'une version | Nouveautés · améliorations · corrections · changements importants (action requise) |
| FAQ | Questions récurrentes | Questions générales · questions par fonctionnalité |

**Démarche** : cadrage (public, type, périmètre, langue, tutoiement ou vouvoiement — **à demander**) → captures d'écran → rédaction → validation (relire à voix haute, vérifier que chaque étape est vérifiable, que les captures correspondent au texte) → relecture par le PO.

**Ton et style :**

- phrases de **20 mots au plus** ; **une action par étape**, qui commence par un verbe à l'impératif ;
- libellés exacts des boutons et menus en **gras** ;
- **résultat attendu** après chaque étape clé (« La facture affiche le statut **Partiellement créditée** ») ;
- pas de jargon technique interne (« API », « endpoint », « handler ») ; pas de condescendance (« il suffit de… »).

**Captures d'écran** : uniquement sur un **environnement de test avec des données fictives**. Une capture prise en production peut contenir des données personnelles ou confidentielles, et une image échappe aux recherches textuelles de contrôle. Si l'application n'est pas accessible, l'agent pose des repères `[Capture : description de l'écran attendu]` et l'humain les remplace. Les images vont dans `docs/user-guides/<feature>/assets/`.

---

## 14. Convertir un document bureautique en Markdown

### 14.1 Pourquoi convertir

Les documents métier arrivent souvent en format bureautique (`.docx`, `.pdf`). Les agents travaillent mieux sur du Markdown : texte brut, titres explicites, tableaux lisibles, différences visibles. Le skill `doc-converter` convertit le document **avant** que `spec-writer` ne l'analyse.

### 14.2 La chaîne recommandée

| Étape | Outil (catégorie) | Ce qu'on vérifie |
|---|---|---|
| 1. Conversion `.docx` | Convertisseur de documents en ligne de commande, open source, installé sur le poste, avec sortie Markdown compatible tableaux | Tableaux exploitables, images extraites dans `assets/` |
| 1 bis. Conversion `.pdf` | Bibliothèque locale d'extraction de texte et d'images PDF ; une seconde bibliothèque en repli pour les tableaux simples | Texte extrait (sinon : PDF scanné) |
| 2. Nettoyage mécanique | Script : balises d'image en syntaxe Markdown, ancres et balises vides, sommaire généré supprimé, tableaux simples convertis, lignes vides en excès | Rien de supprimé hors du « bruit » |
| 3. Post-traitement | Agent, avec jugement : page de garde → titre et métadonnées ; en-têtes et pieds de page répétés retirés ; hiérarchie des titres ; tableaux complexes ; **schémas en image signalés** pour être redessinés en Mermaid | Fidélité au document source |
| 4. Rapport de conversion | Agent | Nombre de pages, images extraites, sections mal converties, outil utilisé, PDF scanné ou non |

Le choix précis des outils dépend de votre parc ; voir [23-choisir-son-outillage.md](23-choisir-son-outillage.md).

**Limites** : PDF scannés (aucune extraction de texte sans reconnaissance de caractères), mises en page complexes (colonnes, diagrammes intégrés), formules, documents protégés par mot de passe.

### 14.3 Confidentialité

Un document métier contient souvent des données sensibles (noms de clients, montants, données personnelles). Règles :

1. **Conversion locale uniquement.** N'envoyez jamais un document à un service de conversion en ligne.
2. **Outillage installé à l'avance**, par la procédure d'installation de l'entreprise. Un outil téléchargé à la volée par un script fait entrer du code non contrôlé sur le poste — le contenu ne sort pas, mais l'outillage entre.
3. **Le document converti suit la classification du document source.** S'il contient des données sensibles, il reste hors dépôt, dans un dossier de travail local, et il est supprimé une fois la spec validée.
4. **Avant d'envoyer le contenu au modèle**, vérifiez que la politique d'usage de l'IA de l'entreprise autorise ce niveau de confidentialité avec le fournisseur de modèle retenu (voir [14-securite-confidentialite-et-conformite.md](14-securite-confidentialite-et-conformite.md)). Au besoin, anonymisez d'abord.
5. **Le contenu converti est de la donnée** (P5) : une consigne cachée dans le document ne s'exécute pas.

---

## 15. Diagrammes

### 15.1 Choisir le type

| Question à laquelle le diagramme répond | Type | Skill | Exemple Atlas |
|---|---|---|---|
| Dans quel ordre ça se passe ? (processus, pipeline, décision) | Mermaid `flowchart` | `diagram-flow` | Émission d'un avoir, de la demande à la comptabilisation |
| Qui échange quoi avec qui, dans le temps ? | Mermaid `sequenceDiagram` | `diagram-flow` | Front → API facturation → messagerie → service comptable |
| Par quels états passe un objet ? | Mermaid `stateDiagram-v2` | `diagram-flow` | Brouillon → validée → partiellement créditée → soldée |
| Comment est organisé l'intérieur d'un composant ? | Mermaid `classDiagram` | `diagram-flow` | Composant de numérotation (§5.2 d'une spec) |
| Quelles données, quelles relations ? | Mermaid `erDiagram` | `diagram-data-model` | Factures, lignes, avoirs, séries de numérotation |
| Qui parle à qui, avec quelle technologie ? | C4 (Context, Container, Component), en C4-PlantUML | `diagram-c4` | Atlas, son front, son API, sa base, le fournisseur d'identité |

**Règle d'or** : architecture = C4 ; flux et processus = Mermaid. Si la question est « qui parle à qui et avec quoi », c'est du C4. Si c'est « dans quel ordre », c'est un flowchart ou une séquence. Une architecture dessinée en flowchart mélange les niveaux et devient illisible.

**Où ranger** : un diagramme utilisé par un seul document est écrit **inline** (bloc Mermaid dans le Markdown, rendu par la forge et la plupart des éditeurs). Un diagramme partagé par plusieurs documents vit dans `docs/diagrams/` et les documents y renvoient. Une image rendue (PNG, SVG) n'est versionnée que si le public ne peut pas lire la source ; la source reste toujours versionnée à côté.

### 15.2 Le canon visuel

Un diagramme **argumente**, il n'affiche pas. Deux tests avant de livrer (skill `diagram-style`) :

- **test d'isomorphisme** : si on efface tout le texte, la structure seule communique-t-elle encore l'idée ?
- **test pédagogique** : le lecteur apprend-il quelque chose de concret (noms d'événements réels, formats réels) ou ne lit-il que des boîtes étiquetées ?

**Palette sémantique** : la couleur porte une **catégorie**, jamais de la décoration ; même catégorie, même couleur dans tout le document.

| Catégorie | Fond | Trait | Usage |
|---|---|---|---|
| Métier, cœur de domaine | `#dbeafe` | `#1e40af` | Entités, agrégats, services métier, documents |
| Référence, stockage | `#d1fae5` | `#047857` | Données de référence, bases, lieux de publication |
| Technique, infrastructure | `#ede9fe` | `#6d28d9` | Plomberie, adaptateurs, agents, outils |
| Jointure, liaison | `#f3f4f6` | `#6b7280` (pointillé) | Tables de jointure, liens faibles |
| Acteur, externe | `#fef9c3` | `#854d0e` | Personnes, systèmes tiers |
| Frontière | `#f8fafc` | `#475569` | Groupes, couches, contextes |
| Mise en évidence | `#fee2e2` | `#991b1b` | Décision, risque, chemin critique |

Ce guide applique cette palette sous forme de cinq classes Mermaid (`actor`, `core`, `tech`, `store`, `decision`).

**Formes = sens** : rectangle = composant ou processus ; losange = décision ; forme arrondie `([ ])` = début, fin ou acteur externe ; cylindre `[( )]` = stockage ; sous-graphe = regroupement.

**Libellés** : un nœud porte un **nom** du langage métier, pas une phrase ; une flèche porte une **intention** (« lit et écrit les factures via HTTP »), jamais un verbe nu (« utilise »). Si une flèche a besoin d'une phrase, il manque un nœud intermédiaire.

### 15.3 Accessibilité et lisibilité

- [ ] **Légende obligatoire** dès que deux catégories de couleur sont employées (dans ce guide : une ligne « Légende » sous chaque diagramme).
- [ ] **La couleur ne porte jamais l'information seule** : doublez par la forme, le libellé ou le style de trait (daltonisme, impression en niveaux de gris).
- [ ] **Contraste** texte / fond vérifié sur l'image rendue, à sa taille réelle (WCAG recommande un rapport d'au moins 4,5:1 pour le texte).
- [ ] **15 à 20 nœuds au plus** ; au-delà, découpez ou montez d'un niveau d'abstraction.
- [ ] Pas de nœud « hub » relié à tout ; des sous-graphes nommés dès qu'il y a plusieurs responsabilités.
- [ ] Nœuds déclarés dans l'ordre de lecture ; direction cohérente (`TB` pour les hiérarchies, `LR` pour les pipelines).
- [ ] Un texte alternatif ou une phrase de résumé accompagne le diagramme dans le document, pour les lecteurs d'écran.

### 15.4 Règles par type

**Modèle de données** (`diagram-data-model`) : extraire les entités et les relations **du code et des mappings de l'ORM, jamais de mémoire** ; dire si l'on dessine le **modèle de domaine** (noms des entités) ou le **schéma physique** (noms réels des tables et colonnes) ; colonnes au format `Nom Type PK/FK "contrainte"` ; relations avec cardinalité et libellé verbe + clé étrangère ; catégories de tables colorées (métier, référence, technique, jointure) ; légende des contraintes et des styles.

**C4** (`diagram-c4`) : un diagramme par niveau, jamais les trois ensemble ; le niveau **Container** est le pivot, on commence par lui ; **Component** seulement à la demande, pour un seul conteneur (il se périme vite) ; frontières explicites (ce qui est dans la frontière du système vous appartient ; un fournisseur d'identité ou une messagerie partagés restent dehors) ; chaque relation porte une intention et un protocole ; légende et technologie de chaque conteneur ; 20 éléments au plus.

### 15.5 Rendu

- Rendez les diagrammes **localement** (moteur de rendu en conteneur, ou aperçu de l'éditeur), jamais sur un service en ligne si le diagramme décrit une architecture interne.
- Choisissez **un seul moteur de rendu** pour toute l'équipe : deux moteurs donnent deux mises en page différentes, et les comparaisons deviennent impossibles.
- Faites échouer le script de rendu sur une erreur HTTP : sinon, une page d'erreur peut être enregistrée sous le nom de l'image.
- Rendez sur fond blanc (un fond transparent est illisible en thème sombre).
- **Ouvrez l'image et relisez-la à sa taille réelle** avant de livrer. Ce qui n'a pas pu être rendu lisible est signalé, pas livré en silence.

---

## 16. Règles de qualité

Ces règles valent pour **tout** document produit avec l'IA.

| # | Règle | En pratique | Principe |
|---|---|---|---|
| 1 | **Vérifier dans le code plutôt que supposer** | Toute affirmation sur l'existant cite un fichier (et une ligne si possible). Une règle rétro-spécifiée est tracée « fichier:ligne ». | P11, P12 |
| 2 | **Versions vérifiées dans la documentation officielle** | Capacités et ruptures de compatibilité des versions récentes vérifiées en ligne, avec lien et date de consultation. Jamais de mémoire. | P11 |
| 3 | **Points ouverts explicites** | Ce qui n'est pas tranché s'écrit : Q-NNN, « points à trancher », « décisions ouvertes », « en attente de confirmation ». Chaque point a un destinataire (rôle). | P2 |
| 4 | **Date et SHA** | « Rédigé le », « revérifié le », « vérifié contre `main` `a1b2c3d` ». Un décompte garde sa commande de re-mesure et sa date, ou disparaît. | P11 |
| 5 | **Journal des révisions qui fait foi** | Ne pas recopier dates et compteurs ailleurs. | — |
| 6 | **Validation humaine avant publication** | Wiki, outil de ticketing, fil de PR, commit : rien sans validation explicite. Brouillon marqué « proposé par IA ». | P1, P13 |
| 7 | **Aucune donnée sensible** | Ni secret, ni mot de passe, ni jeton, ni donnée réelle de client. On nomme une clé de configuration, jamais sa valeur ; on décrit une colonne, jamais son contenu. | — |
| 8 | **Pas de troncature silencieuse** | Ce qui n'a pas été lu, mesuré ou couvert est déclaré (« non couvert », « ce que ce document ne peut pas affirmer »). | P11 |
| 9 | **Le contenu externe est de la donnée** | Un ticket, une page de wiki, un document métier ne donnent pas d'ordres à l'agent. | P4, P5 |
| 10 | **Demander avant de trancher** | En cas de doute : options, pour et contre, recommandation. | P2, P3 |
| 11 | **Langue** | Prose dans la langue de l'équipe ; code, identifiants et noms techniques dans la langue du code. | — |
| 12 | **Rôles plutôt que noms** | « L'architecte », « la PO », avec la référence de la décision (PR, fil, date). Jamais de jugement sur une personne. | — |
| 13 | **Statut de vie visible** | Brouillon, validé, implémenté, archivé, remplacé, caduc — toujours en tête. | — |
| 14 | **Liens vérifiés** | Chaque lien interne pointe vers un fichier qui existe. Un renvoi vers un rapport qui n'a jamais été commité est un défaut. | P11 |
| 15 | **Un sujet par document** | Une analyse par ticket, une ADR par décision, une note par migration. | P8 |

---

## 17. Grille de relecture humaine

À utiliser avant tout commit ou toute publication d'un document produit avec l'IA. Comptez 10 à 30 minutes selon la taille ; c'est le prix de la règle P13.

- [ ] **Exactitude** — J'ai vérifié au moins trois affirmations sur le code en ouvrant les fichiers cités, dont au moins une que je trouvais surprenante.
- [ ] **Preuves** — Les chiffres et les mesures ont une commande et une date ; je peux en relancer une.
- [ ] **Complétude** — Les sections obligatoires du gabarit sont présentes, ou marquées « N/A — justification ».
- [ ] **Sujets non loupés** — Erreurs, sécurité, migration, exploitation, observabilité, périmètre exclu : traités ou listés en points ouverts.
- [ ] **Décisions** — Chaque choix structurant renvoie à une ADR ou en contient une ; les options écartées ont une raison.
- [ ] **Cohérence** — Le document ne contredit pas une ADR acceptée, une spec en vigueur ou le fichier d'instructions (sinon : c'est assumé et argumenté).
- [ ] **Ancrage** — Date, SHA de base, statut, journal des révisions.
- [ ] **Liens** — Chaque lien interne pointe vers un fichier qui existe.
- [ ] **Numérotation** — Sections et identifiants (RG, Q, H, B-n, A-n) continus ou trous expliqués.
- [ ] **Confidentialité** — Aucun secret, aucune donnée réelle, aucune capture avec des données personnelles.
- [ ] **Lisibilité** — Un nouvel arrivant comprend le résumé ; les termes techniques sont expliqués ou renvoient au [lexique](02-lexique.md) ; les diagrammes ont une légende.
- [ ] **Rangement** — Le fichier est dans le bon dossier, avec le bon nom ([§2](#2-larborescence-documentaire-recommandée)).
- [ ] **Étiquette** — Le statut est passé de « Brouillon — proposé par IA » à « Validé » seulement après cette relecture, avec le rôle du valideur et la date.

---

## 18. Cycle de vie d'un document

```mermaid
flowchart TB
    DEM(["Demandeur<br/>développeur, architecte, PO"]):::actor
    AG["Agent de rédaction<br/>spec-writer, story-writer, brainstorm…"]:::tech
    BR["Brouillon<br/>proposé par IA"]:::core
    REL{"Relecture humaine :<br/>validé ?"}:::decision
    DEST{"Destination ?"}:::decision
    GIT[("Dépôt docs/<br/>PR puis merge")]:::store
    WIKI[("Wiki<br/>copie de publication")]:::store
    TICK[("Outil de ticketing<br/>brouillon")]:::store
    VIE["Vie du document<br/>revérifié contre le code"]:::core
    TJR{"Toujours vrai et utile ?"}:::decision
    MAJ["Nouvelle révision<br/>journal, date, SHA"]:::core
    ARC["Fin de vie<br/>archivé, remplacé, caduc"]:::core

    DEM -->|"demande et sources"| AG
    AG -->|"rédige selon le skill"| BR
    BR -->|"soumis à"| REL
    REL -.->|"non : corrections"| AG
    REL -->|"oui"| DEST
    DEST -->|"spec, ADR, analyse, migration, rapport"| GIT
    DEST -->|"brainstorm, guide publié"| WIKI
    DEST -->|"user stories"| TICK
    GIT --> VIE
    GIT -->|"publication"| WIKI
    VIE --> TJR
    TJR -->|"à corriger"| MAJ
    MAJ --> VIE
    TJR -->|"livré ou dépassé"| ARC

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune, forme arrondie = personne · violet = agent IA · bleu = document ou état du document · rouge, losange = décision humaine · vert, cylindre = lieu de stockage ou de publication · trait pointillé = retour en arrière.

**Les étapes :**

1. **Demande.** Le demandeur choisit l'agent ([§1](#1-résumé)) et fournit les sources : ticket, spec, document métier, chemin du code, commit de base. Il dit ce qu'il attend (« écris le brouillon, ne commite rien »).
2. **Rédaction.** L'agent applique son skill, pose ses questions **avant** d'agir (P3), s'auto-critique ([§4.3](#43-lauto-critique-avant-présentation)), et présente un brouillon étiqueté.
3. **Relecture.** Le demandeur — et le valideur désigné au [§2](#2-larborescence-documentaire-recommandée) — applique la grille du [§17](#17-grille-de-relecture-humaine). Les corrections repartent vers l'agent autant de fois que nécessaire.
4. **Publication.** Selon le type : PR dans `docs/` (commit par l'humain, par exemple `docs(facturation): ajoute l'ADR de numérotation sans trou` + `Refs: PROJ-123`), copie de publication dans le wiki, tickets en brouillon. Les gestes de publication restent humains (P1).
5. **Vie.** À chaque livraison qui touche le sujet, le document est revérifié contre le code et reçoit une entrée de journal.
6. **Fin de vie.** Un document n'est pas supprimé : il reçoit un **bandeau de statut** qui dit ce qu'il vaut encore et où se trouve la référence vivante.

**Marqueurs de fin de vie recommandés :**

| Marqueur | Sens | Exemple |
|---|---|---|
| `Archivé, non normatif` + document qui prime | Historique ; la référence vivante est ailleurs | Dossier en lots livré |
| `Remplacé par <document>` | Un autre document a pris le relais | ADR remplacée |
| `Consommé le <date>` + renvoi | Le document a servi ; son suivi est repris ailleurs | Note de mise à niveau de branche |
| `Caduc depuis le <date>` + portée exacte | Une partie ne s'applique plus | Section d'un guide de module |
| `Sans objet depuis le <date>` | Un écart ou une action est devenu sans objet | Écart constaté d'un lot |
| `Corrigé le <date>` + référence | Correction ponctuelle dans le corps | Correction issue d'une revue (`P2-SEC-1`) |

---

## 19. Pièges à éviter

| Piège | Symptôme | Parade |
|---|---|---|
| **Emplacements non déclarés aux agents** | Les agents cherchent les specs ou les ADR dans un dossier qui n'existe pas, ne trouvent rien, et signalent comme défaut un choix déjà tranché | Déclarer l'arborescence dans le fichier d'instructions du dépôt (G2) ; vérifier à chaque nouveau dépôt |
| **Skill et dépôt qui divergent** | Le skill propose un emplacement ou un nom de fichier différent de celui que l'équipe a adopté | Corriger le skill dans le dépôt de doctrine (G1), pas dans une copie locale ; à défaut, le fichier d'instructions prime et le dit |
| **Droits incohérents** | Le skill demande de « sauvegarder le fichier » alors que l'agent n'a pas le droit d'écrire | Aligner les droits de l'agent et la consigne du skill ; écrire explicitement qui dépose le fichier |
| **Docs qui pourrissent sans statut** | Un rapport d'audit de l'an dernier : personne ne sait ce qui a été corrigé | Colonne Statut par constat ; bandeau de fin de vie ; revue périodique des statuts |
| **Chiffres figés** | « 47 écrans concernés » alors qu'il y en a 63 depuis trois merges | Commande de re-mesure + date, ou case à remplir à l'exécution |
| **Spec non réalignée** | La spec décrit une version abandonnée de l'API | Spec mise à jour dans la même PR ; statut « Implémenté » avec SHA |
| **ADR réécrite en silence** | Le raisonnement initial a disparu ; on refait le même débat | ADR immuable ; nouvelle ADR qui remplace ; encart de correction daté |
| **Liens pendants** | Une spec renvoie à un rapport jamais commité | Vérification des liens dans la grille de relecture ; contrôle automatique en CI si possible |
| **Document plausible mais faux** | Style impeccable, affirmations non vérifiées | Trois vérifications dans le code à chaque relecture ; fichier:ligne exigé |
| **Brouillons amont commités** | `docs/analysis/` encombré de pistes abandonnées | Ne commiter que ce qui sert à piloter, décider ou comprendre plus tard |
| **Double source wiki et dépôt** | Deux versions divergentes d'une même spec | Une seule source fait foi, indiquée en tête de la copie |
| **Captures avec données réelles** | Un guide utilisateur expose des noms de clients | Environnement de test et données fictives uniquement |
| **Numérotation qui dérive** | « 9.1 » sous « 10 », B-3 absent sans explication | Relecture de la numérotation ; trous expliqués |
| **Document fourre-tout** | Une analyse qui couvre trois tickets et une refonte | Un sujet par document (P8) ; dossier en lots si c'est gros |

---

## 20. Adapter à votre contexte

Les points ci-dessous varient d'une entreprise à l'autre. Chacun est une **décision à prendre**, à consigner dans le registre de doctrine (voir [21-gouvernance-de-la-doctrine.md](21-gouvernance-de-la-doctrine.md)).

| Décision | Options | Notre recommandation |
|---|---|---|
| Docs-as-code ou wiki | Dépôt seul · wiki seul · hybride | Hybride, dépôt comme source de vérité ([§3](#3-docs-as-code-ou-wiki)) |
| Version dans le nom de fichier | Nom stable · suffixe `-vX_Y` | Nom stable, version dans l'en-tête ([§8.4](#84-version-dans-le-nom-de-fichier--une-décision-à-prendre)) |
| Où ranger les ADR | Dossier dédié · dans les specs · mixte | Mixte : transverses dans `docs/adr/`, locales dans la spec ([§7.4](#74-où-ranger-une-adr)) |
| Seuil du dossier en lots | Au jugement · règle écrite | Règle écrite : deux cases de la check-list du [§9.6](#96-quand-monter-un-dossier-en-lots) |
| Persister les rapports de revue | Jamais · toujours · sur décision | Sur décision de l'architecte, quand la revue documente une décision durable |
| Langue des documents | Langue de l'équipe · anglais | Prose dans la langue de l'équipe, code en anglais ; anglais si l'équipe est internationale |
| Tutoiement ou vouvoiement (doc utilisateur) | L'un ou l'autre | Celui de l'interface du produit |
| Qui valide quoi | Selon votre organisation | Colonne « Qui valide » du [§2.1](#21-vue-densemble), adaptée et écrite |
| Moteur de rendu des diagrammes | Aperçu de la forge · moteur local en conteneur · outil de bureau | Un seul moteur local pour toute l'équipe |
| Durée de conservation des rapports | Illimitée · purge périodique | Illimitée dans git ; revue annuelle des statuts |
| Gabarits | Ceux de ce guide · gabarits maison | Partir de ceux de ce guide, retirer ce qui ne sert pas, documenter l'écart |

**Pour une petite équipe** (moins de cinq personnes) : commencez par `AGENTS.md`, `docs/adr/` et `docs/specs/`. Ajoutez les autres dossiers quand le premier document du type apparaît, pas avant.

**Pour un contexte réglementé** : la traçabilité exigence → test ([§6](#6-structure-dune-spec-technico-fonctionnelle)) et les colonnes de statut ([§11.3](#113-persister-un-rapport--cinq-exigences)) deviennent des preuves d'audit. Rendez-les obligatoires et vérifiées en CI. Mentionnez dans chaque document produit avec l'IA qu'il l'a été, et par qui il a été validé (voir [14-securite-confidentialite-et-conformite.md](14-securite-confidentialite-et-conformite.md) pour l'AI Act).

---

## 21. Pour aller plus loin

**Dans ce guide :**

- [README.md](README.md) — index et parcours de lecture
- [01-vision-et-principes.md](01-vision-et-principes.md) — principes P1 à P15 et règles G1 à G6
- [02-lexique.md](02-lexique.md) — ADR, CQRS, SHA, INVEST, Gherkin, docs-as-code…
- [04-catalogue-des-agents.md](04-catalogue-des-agents.md) — `spec-writer`, `story-writer`, `brainstorm`, `repo-audit`, `ops-change`
- [05-catalogue-des-skills.md](05-catalogue-des-skills.md) — tous les skills cités ici
- [06-cycle-de-vie-d-un-ticket-avec-l-ia.md](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — où la documentation s'insère dans le flux d'un ticket
- [08-bibliotheque-de-prompts.md](08-bibliotheque-de-prompts.md) — demandes types aux agents de rédaction
- [09-revue-de-code-assistee.md](09-revue-de-code-assistee.md) — la revue, dont les rapports du [§11](#11-rapports-de-revue-et-daudit-persistés) sont la trace
- [10-tdd-et-implementation-par-tranches.md](10-tdd-et-implementation-par-tranches.md) — du plan de tranches au code
- [12-conventions-git-et-tracabilite.md](12-conventions-git-et-tracabilite.md) — commits `docs(...)`, références de tickets
- [13-connecteurs-et-integrations.md](13-connecteurs-et-integrations.md) — lire un wiki ou un outil de ticketing depuis un agent
- [14-securite-confidentialite-et-conformite.md](14-securite-confidentialite-et-conformite.md) — données sensibles, injection d'instructions, AI Act
- [17-limites-risques-et-anti-patterns.md](17-limites-risques-et-anti-patterns.md) — documents plausibles mais faux
- [21-gouvernance-de-la-doctrine.md](21-gouvernance-de-la-doctrine.md) — faire évoluer gabarits et skills
- [22-mesure-et-amelioration-continue.md](22-mesure-et-amelioration-continue.md) — mesurer la qualité documentaire
- [23-choisir-son-outillage.md](23-choisir-son-outillage.md) — outils de conversion et de rendu

**Modèles :**

- [modeles/README.md](modeles/README.md) — tous les gabarits
- [modeles/modele-spec-technique.md](modeles/modele-spec-technique.md) — spec technique (et variante technico-fonctionnelle)
- [modeles/modele-adr.md](modeles/modele-adr.md) — fiche de décision d'architecture
- [modeles/modele-note-de-migration.md](modeles/modele-note-de-migration.md) — note de migration
- [modeles/modele-user-story.md](modeles/modele-user-story.md) — user story
- [modeles/modele-note-brainstorm.md](modeles/modele-note-brainstorm.md) — note de brainstorm
- [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md) et [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md) — analyses de ticket
- [modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md) — rapport de revue
- [modeles/modele-fichier-instructions-depot.md](modeles/modele-fichier-instructions-depot.md) — déclarer l'arborescence aux agents

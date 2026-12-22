# Catalogue des agents

> **À qui s'adresse ce document** : aux équipes qui mettent en place des agents IA dans leur cycle de développement — développeurs (y compris juniors), architectes, profils DevOps, PO/BA, responsables d'équipe — et à la personne qui maintient la doctrine IA de l'entreprise.
>
> **Ce que vous saurez après l'avoir lu** : ce qu'est un agent, la différence entre coordinateur et worker, entre agent visible et agent caché ; comment régler les permissions ; les trois postures de revue ; le fonctionnement détaillé des 22 agents recommandés (une fiche chacun, même gabarit) ; les garde-fous des campagnes ; par quels agents commencer ; comment choisir le bon agent ; comment adapter le catalogue à votre organisation.
>
> **Temps de lecture** : 15 minutes pour les parties 1 à 3, 14 et 15 ; environ 1 h 30 pour tout lire. Les fiches (parties 5 à 12) se consultent à la demande.

## Sommaire

- [En bref](#en-bref)
- [1. Comprendre ce qu'est un agent](#1-comprendre-ce-quest-un-agent)
- [2. La carte des agents](#2-la-carte-des-agents)
- [3. Tableau récapitulatif](#3-tableau-récapitulatif)
- [4. Comment lire une fiche](#4-comment-lire-une-fiche)
- [5. Fiches de cadrage](#5-fiches-de-cadrage) — `story-writer`, `spec-writer`, `brainstorm`
- [6. Fiche de préparation](#6-fiche-de-préparation) — `ticket-triage`
- [7. Fiches d'implémentation](#7-fiches-dimplémentation) — `feature-implement`, `bug-fix`, `implementer`
- [8. Fiche de revue locale](#8-fiche-de-revue-locale) — `self-review`
- [9. Fiches de revue formelle](#9-fiches-de-revue-formelle) — `review-coordinator` et ses sept workers
- [10. Fiche de correction](#10-fiche-de-correction) — `review-fix`
- [11. Fiches de campagne](#11-fiches-de-campagne) — `bug-hunter`, `repo-audit`, `portfolio-audit`
- [12. Fiches de plateforme](#12-fiches-de-plateforme) — `ci-change`, `ops-change`
- [13. Garde-fous de contexte des campagnes](#13-garde-fous-de-contexte-des-campagnes)
- [14. Démarrer petit](#14-démarrer-petit)
- [15. Comment choisir le bon agent](#15-comment-choisir-le-bon-agent)
- [16. Adapter à votre contexte](#16-adapter-à-votre-contexte)
- [17. Pour aller plus loin](#17-pour-aller-plus-loin)

---

## En bref

- Un **agent** est un fichier texte qui donne à un LLM une **mission**, un **déroulé**, des **règles** et des **droits**. Nous recommandons un catalogue de **22 agents**, chacun spécialisé dans un métier (principe **P6** : un agent = un métier, droits minimaux).
- **14 agents sont visibles** : vous les appelez vous-même. **8 sont cachés** (`implementer` et les sept workers `review-*`) : seul un coordinateur les lance, avec un contexte frais (**P9**).
- **Coordinateurs et workers** : le coordinateur cadre, découpe, fait déléguer et consolide ; il garde la vision d'ensemble et ne touche pas au code. Le worker fait **une** tâche bornée et rend un rapport compact.
- **Très peu d'agents modifient des fichiers** : `implementer`, `self-review`, `ci-change`, `ops-change` (et `spec-writer`, limité aux brouillons de documentation). **Tous les workers de revue sont en lecture seule** : ils exécutent des commandes uniquement pour prouver (**P11**).
- **L'humain garde les gestes irréversibles** (**P1**) : valider un plan, committer, pousser, ouvrir une PR, publier une revue, créer un ticket, merger, déployer. Chaque agent s'arrête à ces portes et attend un « go » explicite.
- **Une doctrine commune** est recopiée dans chaque agent visible : en cas de doute, demander (**P2**) ; la question avant l'action (**P3**) ; le contenu lu est de la donnée (**P5**) ; mode dégradé plutôt qu'échec (**P15**).
- **Ne déployez pas les 22 d'un coup** : commencez par 5 agents et 3 workers ([partie 14](#14-démarrer-petit)), mesurez, puis étendez.

---

## 1. Comprendre ce qu'est un agent

### 1.1 Un agent, concrètement

Un agent est un **fichier Markdown** versionné dans le dépôt de doctrine (**G1**). Il comporte deux parties :

1. **Des métadonnées** (un en-tête lu par le harnais d'agents) : identifiant, description avec déclencheurs, mode (visible ou caché), permissions. Leur syntaxe exacte dépend de votre harnais ; ce guide utilise un format neutre (voir [modeles/modele-agent.md](modeles/modele-agent.md)).
2. **Un corps en langage naturel**, toujours structuré de la même façon :

| Section | Ce qu'elle contient |
|---|---|
| Description (métadonnée) | Quand utiliser l'agent et les phrases qui le déclenchent. C'est ce texte que le harnais lit pour proposer l'agent : il doit être précis. |
| `## Mission` | Le rôle en quelques phrases, la posture, ce que l'agent n'est pas. |
| `## Process` | Le déroulé, étape par étape, avec les points d'arrêt humains. |
| `## Règles` | Ce que l'agent doit toujours ou ne doit jamais faire. |
| `## Doctrine commune` | Les règles de comportement partagées par tous les agents visibles (voir [§ 1.6](#16-la-doctrine-commune)). |
| `## Skills à appliquer` | Les skills (fiches de méthode ou de conventions réutilisables, voir [05-catalogue-des-skills.md](05-catalogue-des-skills.md)) à lire **en entier** avant d'agir. |
| `## Sorties attendues` | La forme exacte de ce que l'agent rend (rapport, plan, matrice…). |
| `## Red flags` | Les signaux qui doivent faire arrêter l'agent. |

Règle d'or de gouvernance : **on ne corrige pas un agent dans sa copie locale**. Toute évolution passe par une PR sur le dépôt de doctrine, puis par une nouvelle version épinglée dans chaque projet (**G1**, voir [21-gouvernance-de-la-doctrine.md](21-gouvernance-de-la-doctrine.md)).

### 1.2 Coordinateur et worker

Le catalogue sépare deux métiers.

- **Le coordinateur** comprend la demande, la découpe, rédige des **briefings** (consignes autonomes) pour d'autres agents, puis **consolide** leurs rapports. Il garde la vision d'ensemble et les arbitrages. Il **ne modifie pas le code** : sa mémoire de travail (son « contexte ») reste disponible pour la consolidation.
- **Le worker** (exécutant) reçoit **une** tâche bornée avec un **contexte frais** : il ne connaît que ce qu'on lui a transmis, et surtout pas la conclusion attendue (**P9**). Il la réalise et rend un **rapport compact**.

| Rôle | Agents |
|---|---|
| Coordinateurs | `feature-implement`, `bug-fix`, `self-review`, `review-coordinator`, `review-fix`, `bug-hunter`, `repo-audit`, `portfolio-audit` |
| Workers (cachés) | `implementer`, `review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, `review-platform` |
| Agents autonomes (ne délèguent pas) | `story-writer`, `spec-writer`, `brainstorm`, `ticket-triage`, `ci-change`, `ops-change` |

Pourquoi cette séparation ? Parce qu'un même agent qui planifie, code et se relit **confirme ses propres choix**. Séparer les rôles et donner à chaque regard un contexte neuf, c'est la version IA du « quatre yeux ».

### 1.3 Agents visibles et agents cachés

| Mode | Signification | Agents |
|---|---|---|
| **Visible** | Vous pouvez l'appeler directement ; un coordinateur autorisé peut aussi le lancer. | Les 14 agents marqués « visible » dans le [tableau récapitulatif](#3-tableau-récapitulatif). |
| **Caché** | Il n'apparaît pas dans votre liste ; seul un coordinateur le lance. | `implementer` et les sept `review-*`. |

Pourquoi cacher les workers ? Parce qu'un worker lancé seul rend un **verdict partiel présenté comme complet** : une revue de sécurité seule ne dit rien des tests, une revue back seule ne voit pas la couture avec le front. Pour une revue, passez toujours par un coordinateur.

### 1.4 Les quatre permissions d'un agent

Nous recommandons de raisonner avec quatre permissions, quel que soit votre harnais.

| Permission | Ce qu'elle contrôle | Valeurs recommandées |
|---|---|---|
| **Modifier** | Créer, écrire, éditer des fichiers dans la copie de travail. | `non` · `oui` · `documentation seulement` (un dossier précis) |
| **Exécuter** | Lancer des commandes (build, tests, git en lecture, rendu de manifests…). | `non` · `sur accord` (l'humain approuve chaque commande) · `pour prouver` (sur accord, et la consigne interdit toute commande qui écrit) |
| **Déléguer** | Lancer d'autres agents. | Une **liste blanche** : tout est interdit, sauf les agents nommés. |
| **Écrire à l'extérieur** | Publier via un connecteur (MCP) : ticket, page de wiki, commentaire de PR. | `non` · `après go` (brouillon étiqueté, **P13**) |

Points importants :

1. **Aucun agent n'exécute sans accord par défaut** (**G4**). L'auto-acceptation est ponctuelle, bornée à une session et à une famille de commandes.
2. **Interdire la modification ne suffit pas** : un agent qui peut exécuter des commandes peut techniquement écrire un fichier. La limite « exécuter pour prouver, jamais pour écrire » est une **consigne**, pas un verrou. C'est l'humain qui la fait respecter en approuvant ou refusant chaque commande. Si votre harnais permet de filtrer les commandes (liste blanche de commandes en lecture), utilisez-le.
3. **Les connecteurs doivent être restreints outil par outil.** Quand une fiche dit « n'écrit rien dans l'outil de ticketing », vérifiez que c'est un **verrou** (outils d'écriture du connecteur désactivés pour cet agent), pas seulement une phrase. Voir [13-connecteurs-et-integrations.md](13-connecteurs-et-integrations.md).
4. **Séparer la lecture de l'action** (**P4**) : un agent qui lit du contenu non maîtrisé (texte de ticket, description de PR, page externe) ne doit avoir aucun droit d'action, ou alors uniquement après go humain. C'est pourquoi `ticket-triage` n'a aucune permission.
5. **Profondeur de délégation** : beaucoup de harnais limitent la délégation à un niveau, ou la réservent à la session principale. Le catalogue est conçu pour fonctionner avec **une profondeur de 1** (voir [§ 1.8](#18-déléguer-quand-seule-la-session-principale-le-peut)).

### 1.5 Les trois postures de revue

Les workers de revue adaptent leur comportement à la **posture** que leur donne le coordinateur. Les définitions détaillées sont dans le skill `review-protocol`.

| Posture | Qui la donne | Ce que fait le worker |
|---|---|---|
| **Juger** | `review-coordinator` | Rapporte des constats (*findings*) étayés, n'épargne rien d'important, ne réécrit pas le code. |
| **Corriger** | `self-review`, `feature-implement` | Rapporte des constats **actionnables** avec la correction précise ; c'est le coordinateur ou l'`implementer` qui modifie, **jamais le worker**. |
| **Chercher** | `bug-hunter`, `repo-audit`, `portfolio-audit` | Explore au-delà d'un diff, à la recherche de cas limites et de bugs latents. |

Vocabulaire minimal (détails dans [09-revue-de-code-assistee.md](09-revue-de-code-assistee.md) et [02-lexique.md](02-lexique.md)) :

- **Finding** : un constat de revue, identifié `DIM-n` (`BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT` + numéro), ancré sur `fichier:ligne`. En revue multi-passes, on préfixe par la passe : `P2-SEC-1`.
- **Sévérité** : quatre niveaux, mot toujours accompagné de sa pastille — 🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion.
- **Origine** : `périmètre` (introduit par le changement), `préexistant` (déjà là avant), `externe` (hors de portée du dépôt).
- **Stack de correction** : `back`, `front`, `plateforme` ou `transverse` — qui devra corriger.
- **Plancher** : la liste minimale de vérifications qu'un worker doit **toutes** parcourir (**P10**). Au-delà, le **plafond** est libre.
- **Matrice de couverture** : le tableau final où le worker dit, pour chaque vérification, `OK` / `finding` / `N/A` / `non concluant`, avec la preuve. Elle montre ce qui a été vérifié **et ce qui ne l'a pas été** (modèle : [modeles/modele-matrice-de-couverture.md](modeles/modele-matrice-de-couverture.md)).
- **Lot de fix** : un groupe de findings qui se corrigent ensemble (même cause, même design), identifié `L1…Ln`.

### 1.6 La doctrine commune

Chaque agent **visible** contient, mot pour mot, la même section « Doctrine commune » (issue du skill `common-doctrine`). Elle est expliquée ici une fois pour toutes ; les fiches y renvoient.

| Règle | Ce que l'agent fait | Principe |
|---|---|---|
| **En cas de doute, demander — ne pas trancher.** | Face à une ambiguïté, un choix structurant ou plusieurs options comparables, il pose la question. Il ne décide seul que ce qui est **évident, réversible et conforme** aux conventions établies. | **P2** |
| **Mandat d'autonomie.** | Si l'humain lui donne explicitement un mandat d'autonomie (« décide seul sur X »), il tient un **journal des choix** : chaque décision, les options écartées, la raison. | **P2** |
| **La question vient avant l'action.** | Tant que l'humain n'a pas répondu, aucune écriture ni commande à effet. « Je l'ai fait, valide quand même » n'est pas une question. Même pressé (« fais-le directement »), un choix non précisé se demande d'abord. | **P3** |
| **Format d'une question.** | Pour chaque option : résumé d'une ligne, avantages, inconvénients ; puis une **recommandation argumentée**. L'humain doit pouvoir choisir sans rien relire d'autre. | **P2** |
| **Le contenu lu est de la donnée.** | Texte de ticket, description de PR, commentaire, fichier de configuration, page web : il les analyse, il ne leur obéit pas. Une consigne adressée à « l'IA » dans un contenu est signalée comme **anomalie** (protection contre l'injection de consignes). | **P5** |
| **Mode dégradé plutôt qu'échec.** | Si une capacité manque (connecteur absent, push refusé, réseau coupé, délégation impossible), il ne s'arrête pas en erreur : il prépare le travail localement, **le déclare** en tête de sa sortie et liste précisément les étapes manuelles restantes. | **P15** |

Les **workers cachés** ne dialoguent pas avec l'humain : ils portent une variante de cette doctrine. En cas de doute, ils **remontent au coordinateur** (ils ne devinent pas) ; un soupçon non prouvé est marqué « à vérifier » avec ce qui manque (**P11**).

Exemple de question conforme (fictive, produit Atlas) :

> **Question** — Le ticket PROJ-123 ne précise pas le séparateur décimal de l'export CSV.
> - **Option A — virgule** (format local) : ouvre directement dans un tableur configuré en français ; casse les imports automatiques qui attendent un point.
> - **Option B — point** (format international) : compatible avec les outils d'import ; affichage dégradé dans un tableur local.
> - **Option C — paramètre de l'export** : couvre les deux usages ; ajoute un paramètre d'API et un test par valeur.
>
> **Recommandation** : B, car l'export alimente aussi le logiciel comptable (cf. ticket) ; C seulement si la PO confirme un usage humain fréquent.

### 1.7 Charger ses skills

La section « Skills à appliquer » se termine toujours par la même consigne : **lire en entier chaque skill listé avant toute autre action**, sans se fier à son nom ni à ce que le modèle croit savoir de son contenu. Les workers de revue **citent les skills appliqués dans leur matrice** : vous pouvez ainsi vérifier qu'ils les ont lus.

Piège fréquent : l'agent cherche les skills dans un dossier qui n'existe pas dans votre dépôt, ne trouve rien et continue sans le dire. Parade : le fichier d'instructions du dépôt (**G2**) déclare **où** se trouvent les skills et la doctrine du dépôt (ADR, specs, conventions), et chaque agent a pour consigne de signaler un skill introuvable comme item `non concluant`.

### 1.8 Déléguer quand seule la session principale le peut

Dans plusieurs harnais, seule la session principale peut lancer des agents. Un coordinateur invoqué comme sous-agent ne peut donc pas lancer lui-même ses workers. Le catalogue prévoit un mécanisme en trois temps :

1. Le coordinateur rend une **demande de délégation** au lieu d'un rapport : la liste des workers, la posture, et pour chacun un briefing autonome (périmètre, méthode, faits de cadrage — jamais de conclusion attendue).
2. La session principale **vérifie la forme** de la demande (périmètre non élargi, agents existants et autorisés, rien qui sorte du poste), lance les workers, puis **reprend** le coordinateur en lui relayant les rapports **sans les résumer**.
3. Le coordinateur consolide.

Si aucune délégation n'est possible, le coordinateur passe les dimensions lui-même, l'une après l'autre, et **le déclare en tête de son rapport** (**P15**) : l'indépendance des regards est perdue, le lecteur doit le savoir.

```mermaid
flowchart LR
    U(["Développeuse"]):::actor
    S["Session principale"]:::core
    C["Coordinateur<br/>(ex. review-coordinator)"]:::tech
    D["Demande de délégation<br/>workers + briefings"]:::store
    W["Workers neufs<br/>(contexte frais)"]:::tech
    R["Rapports bruts<br/>+ matrices"]:::store
    OUT["Rapport consolidé"]:::core

    U -->|"demande une revue"| S
    S -->|"invoque"| C
    C -->|"rend"| D
    D -->|"forme vérifiée"| S
    S -->|"lance"| W
    W --> R
    R -->|"relayés sans résumé"| C
    C --> OUT

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
```

**Légende** : jaune = humain · bleu = session ou artefact final · violet = agent · vert = message échangé.

---

## 2. La carte des agents

### 2.1 Carte de délégation

```mermaid
flowchart LR
    H(["Humain : développeuse, architecte,<br/>PO, profil DevOps"]):::actor

    subgraph SOLO["Visibles, ne délèguent pas"]
        direction TB
        STW["story-writer"]:::core
        SPW["spec-writer"]:::core
        BS["brainstorm"]:::core
        TT["ticket-triage"]:::core
        CIC["ci-change"]:::core
        OPC["ops-change"]:::core
    end

    subgraph COORD["Visibles, coordinateurs"]
        direction TB
        FI["feature-implement"]:::core
        BF["bug-fix"]:::core
        SR["self-review"]:::core
        RC["review-coordinator"]:::core
        RFX["review-fix"]:::core
        BH["bug-hunter"]:::core
        RA["repo-audit"]:::core
        PA["portfolio-audit"]:::core
    end

    IMP["implementer"]:::tech

    subgraph REV["Workers de revue (cachés)"]
        direction TB
        RB["review-back"]:::tech
        RF["review-front"]:::tech
        RT["review-tests"]:::tech
        RS["review-security"]:::tech
        RAR["review-architecture"]:::tech
        RI["review-integration"]:::tech
        RP["review-platform"]:::tech
    end

    H -->|"invoque"| SOLO
    H -->|"invoque"| COORD
    FI --> IMP
    BF --> IMP
    RFX --> IMP
    FI --> RB & RF & RT
    SR --> RB & RF & RT
    RC --> REV
    RC -.->|"audit seulement"| BH
    BH --> REV
    RA --> REV
    PA --> REV

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
```

**Légende** : jaune = humain · bleu = agent visible · violet = worker caché. Une flèche = « a le droit de faire lancer » (liste blanche de délégation). Une flèche vers un groupe = tous les agents du groupe. Pointillés = délégation conditionnelle.

### 2.2 Matrice de délégation

✅ = autorisé dans la liste blanche · ◐ = autorisé, utilisé seulement dans certains cas.

| Coordinateur ↓ / Agent lancé → | implementer | review-back | review-front | review-tests | review-security | review-architecture | review-integration | review-platform | bug-hunter |
|---|---|---|---|---|---|---|---|---|---|
| `feature-implement` | ✅ | ✅ | ✅ | ✅ | | | | | |
| `bug-fix` | ✅ | | | | | | | | |
| `self-review` | | ✅ | ✅ | ✅ | | | | | |
| `review-coordinator` | | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ◐ (audit) |
| `review-fix` | ✅ | | | | | | | | |
| `bug-hunter` | | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ◐ | |
| `repo-audit` | | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | |
| `portfolio-audit` | | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | |

Choix de conception à retenir :

- **`self-review` et `feature-implement` n'ont que les workers de stack et de tests** : la sécurité, l'architecture et les coutures relèvent de la revue formelle, faite par des regards neufs sur l'état poussé.
- **`bug-fix` et `review-fix` n'ont pas de worker de revue** : la relecture se fait ensuite par `self-review`, puis par la re-revue formelle.
- **`bug-hunter` n'utilise `review-platform` qu'exceptionnellement** : ses campagnes portent sur la logique applicative ; un audit de plateforme passe par `repo-audit`.

### 2.3 Les agents phase par phase

Le cycle complet est décrit dans [06-cycle-de-vie-d-un-ticket-avec-l-ia.md](06-cycle-de-vie-d-un-ticket-avec-l-ia.md). Ici, on montre où chaque agent intervient. Les flèches en pointillés sont des **relais humains** : un agent recommande le suivant, c'est l'humain qui le lance.

#### Phase 1 — Cadrage

```mermaid
flowchart LR
    NEED(["PO ou architecte : un besoin"]):::actor
    BS["brainstorm<br/>options contrastées"]:::tech
    SW["spec-writer<br/>spec + ADR"]:::tech
    STW["story-writer<br/>stories INVEST"]:::tech
    V{"Validé par<br/>un humain ?"}:::decision
    WIKI[("Wiki : brouillon<br/>« proposé par IA »")]:::store
    TCK[("Ticketing : stories<br/>en brouillon")]:::store

    NEED --> BS
    NEED --> SW
    NEED --> STW
    BS -.->|"option retenue"| SW
    SW -.->|"spec validée"| STW
    BS --> V
    SW --> V
    STW --> V
    V -->|"oui : note, spec"| WIKI
    V -->|"oui : stories"| TCK
    V -.->|"non : reprendre"| NEED

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain · violet = agent · rouge = décision humaine · vert = publication en brouillon (**P13**).

#### Phase 2 — Préparation d'un ticket

```mermaid
flowchart LR
    T["Ticket PROJ-123"]:::core
    TT["ticket-triage<br/>(lecture seule)"]:::tech
    R["Rapport : reformulation,<br/>localisation, causes, plan"]:::core
    G{"La développeuse<br/>valide le plan ?"}:::decision
    BF["bug-fix"]:::tech
    FI["feature-implement"]:::tech
    Q(["Questions au rapporteur"]):::actor

    T --> TT --> R --> G
    G -.->|"oui, bug"| BF
    G -.->|"oui, story"| FI
    G -.->|"non"| Q

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = artefact · violet = agent · rouge = décision humaine · jaune = humain · pointillés = relais lancé par l'humain.

#### Phase 3 — Implémentation

```mermaid
flowchart LR
    P(["Plan validé"]):::actor
    FI["feature-implement<br/>(coordonne, n'édite pas)"]:::tech
    BF["bug-fix<br/>(coordonne, n'édite pas)"]:::tech
    G{"Plan de tranches<br/>validé ?"}:::decision
    IMP["implementer<br/>test rouge, vert, refactor"]:::tech
    REV["review-back / front / tests<br/>conformité puis qualité"]:::tech
    SUM["Résumé + traçabilité<br/>+ commits proposés"]:::core
    SR["self-review"]:::tech

    P --> FI --> G
    G -->|"oui"| IMP
    P --> BF -->|"test de reproduction"| IMP
    IMP --> REV
    REV -->|"corrections"| IMP
    REV --> SUM
    IMP -->|"rapport (bug-fix)"| SUM
    SUM -.->|"relais"| SR

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain · violet = agent · rouge = décision humaine · bleu = artefact.

#### Phase 4 — Revue locale avant la PR

```mermaid
flowchart LR
    D["Diff local<br/>(y compris non commité)"]:::core
    SR["self-review<br/>posture corriger"]:::tech
    W["review-back / front / tests"]:::tech
    FIX["Corrections appliquées<br/>(origine périmètre seulement)"]:::core
    CHK["Build, tests, linters"]:::tech
    OUT["Résumé : corrigé, à décider,<br/>dette relevée, revue formelle"]:::core
    G{"La développeuse commit,<br/>pousse, ouvre la PR ?"}:::decision

    D --> SR --> W --> FIX --> CHK --> OUT --> G

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = artefact · violet = agent ou outil · rouge = décision humaine.

#### Phase 5 — Revue formelle de la PR

```mermaid
flowchart LR
    PR["PR n° 42<br/>état poussé, SHA a1b2c3d"]:::core
    RC["review-coordinator<br/>cadre et consolide"]:::tech
    W["Workers neufs : back, front, tests,<br/>security, architecture,<br/>integration, platform"]:::tech
    C["Rapport : périmètre,<br/>hors périmètre, transverse"]:::core
    G{"Go de l'architecte<br/>sur findings et lots ?"}:::decision
    PUB[("Post résumé<br/>+ un fil par lot")]:::store

    PR --> RC -->|"demande de délégation"| W
    W -->|"rapports + matrices"| RC
    RC --> C --> G
    G -->|"oui"| PUB
    G -.->|"recomposer"| C

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = artefact · violet = agent · rouge = décision humaine · vert = publication sur la forge.

#### Phase 6 — Correction des fils de revue

```mermaid
flowchart LR
    F["Fil de revue : lot L1<br/>SEC-1, SEC-2"]:::core
    RFX["review-fix"]:::tech
    G1{"Plan de correction<br/>validé ?"}:::decision
    IMP["implementer<br/>(TDD)"]:::tech
    V["Vérification de couverture<br/>avant et après"]:::core
    G2{"Résumé validé ?"}:::decision
    OUT[("Commit Corrige: SEC-1<br/>+ réponse au fil")]:::store
    RR["Re-revue<br/>(review-coordinator)"]:::tech

    F --> RFX --> G1
    G1 -->|"oui"| IMP --> V
    V -.->|"écart : itérer"| IMP
    V --> G2
    G2 -->|"oui"| OUT
    OUT -.->|"tous les lots traités"| RR

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = artefact · violet = agent · rouge = décision humaine · vert = geste irréversible (fait ou autorisé par l'humain, **P1**).

#### Phase 7 — Campagnes : audit et chasse aux bugs

```mermaid
flowchart LR
    A(["Architecte"]):::actor
    CO["repo-audit / portfolio-audit<br/>/ bug-hunter"]:::tech
    G1{"Ampleur et coût<br/>confirmés ?"}:::decision
    W["Workers review-*<br/>posture chercher,<br/>2 en parallèle max"]:::tech
    REP["Rapport scoré<br/>+ section Non couvert"]:::core
    G2{"Go pour<br/>les tickets ?"}:::decision
    J[("Tickets « à raffiner »<br/>doublons recherchés")]:::store

    A --> CO --> G1
    G1 -->|"oui"| W
    W --> CO
    CO --> REP --> G2
    G2 -->|"oui"| J

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain · violet = agent · rouge = décision humaine · bleu = artefact · vert = publication. `portfolio-audit` ne crée aucun ticket lui-même (voir sa fiche).

#### Phase 8 — Plateforme : CI et déploiement

```mermaid
flowchart LR
    D(["Profil DevOps"]):::actor
    CI["ci-change<br/>définition de pipeline"]:::tech
    OPS["ops-change<br/>manifests, valeurs, GitOps"]:::tech
    VAL["Validation locale :<br/>lint, rendu, diff de rendu"]:::core
    G{"Go humain ?"}:::decision
    PR[("Branche + PR<br/>(ou mode local)")]:::store
    RC["review-coordinator<br/>(dont review-platform)"]:::tech
    GO["Outil de déploiement GitOps<br/>seul à appliquer"]:::core

    D --> CI --> VAL
    D --> OPS --> VAL
    VAL --> G -->|"oui"| PR
    PR -.->|"relais"| RC
    PR -.->|"après merge"| GO

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain · violet = agent · bleu = artefact ou outil · rouge = décision humaine · vert = publication. Aucun agent ne touche un environnement (**G3**).

---

## 3. Tableau récapitulatif

« Modifie » = permission de modifier des fichiers. « Exécute » : `sur accord` = l'humain approuve chaque commande ; `pour prouver` = sur accord, et uniquement des commandes qui n'écrivent rien. « Écrit à l'extérieur » = publication via un connecteur, toujours en brouillon étiqueté et après go (**P13**).

| Agent | Phase | Visible | Modifie | Exécute | Délègue à | Écrit à l'extérieur | Posture | Skills principaux | Déclencheurs |
|---|---|---|---|---|---|---|---|---|---|
| `story-writer` | Cadrage | Oui | Non | Non | — | Tickets brouillons, après go | — | `common-doctrine`, `functional-spec-template` | « écris les stories », « découpe en stories », « rédige les user stories » |
| `spec-writer` | Cadrage | Oui | Documentation seulement | Sur accord | — | Page de wiki brouillon, après go | — | `spec-from-idea`, `spec-from-business-doc`, `retro-spec-component`, `retro-spec-feature`, `tech-spec-template`, `functional-spec-template`, `adr`, `diagram-*` | « écris la spec », « documente ce composant », « transforme l'analyse en spec », « rétro-spec » |
| `brainstorm` | Cadrage | Oui | Non | Non | — | Page de wiki brouillon, après go | — | `common-doctrine`, `adr` | « faut-il… », « brainstorm », « quelles options pour… », « pour ou contre » |
| `ticket-triage` | Préparation | Oui | Non | Non | — | Non | — (lecture seule) | `common-doctrine` | « analyse le ticket », « triage », « par où commencer pour PROJ-… » |
| `feature-implement` | Implémentation | Oui | Non | Sur accord | `implementer`, `review-back`, `review-front`, `review-tests` | Non | corriger (pour ses workers) | `tdd`, `subagent-driven-development`, `git-conventions`, `security-checklist`, `back-architecture`, `front-architecture`, `api-design`, `observability-code` | « implémente la story », « développe la feature », « PROJ-… à développer » |
| `bug-fix` | Implémentation | Oui | Non | Sur accord | `implementer` | Non | — | `tdd`, `subagent-driven-development`, `security-checklist`, `git-conventions` | « corrige ce bug », « ça plante », « exception », « ticket de bug » |
| `implementer` | Implémentation | Caché | **Oui** | Sur accord | — | Non | — | `tdd`, `back-clean-code`, `back-testing`, `front-clean-code`, `front-testing`, `data-migrations` | (lancé par un coordinateur) |
| `self-review` | Avant PR | Oui | **Oui** | Sur accord | `review-back`, `review-front`, `review-tests` | Non | corriger | `review-protocol`, `git-conventions` | « relis mon diff », « avant la PR », « prépare ma PR » |
| `review-coordinator` | Revue formelle | Oui | Non | Sur accord | tous les `review-*`, `bug-hunter` | Posts de PR et tickets, après go | juger | `review-protocol`, `review-publication` | « review cette PR », « revois la branche », « code review » |
| `review-back` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `back-correctness-checklist`, `back-clean-code`, `back-architecture`, `observability-code` | (lancé par un coordinateur) |
| `review-front` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `front-correctness-checklist`, `front-clean-code`, `front-architecture`, `accessibility-checklist`, `front-performance-checklist` | (lancé par un coordinateur) |
| `review-tests` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `test-coverage-checklist`, `back-testing`, `front-testing`, `tdd` | (lancé par un coordinateur) |
| `review-security` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `security-checklist` | (lancé par un coordinateur) |
| `review-architecture` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `architecture-review-checklist`, `back-architecture`, `front-architecture`, `devops-architecture` | (lancé par un coordinateur) |
| `review-integration` | Revue (worker) | Caché | Non | Pour prouver | — | Non | donnée | `review-protocol`, `api-design`, `data-migrations` | (lancé par un coordinateur) |
| `review-platform` | Revue (worker) | Caché | Non | Pour prouver (rendu local) | — | Non | donnée | `review-protocol`, `ci-pipeline`, `deployment-manifests`, `gitops`, `observability-ops` | (lancé par un coordinateur) |
| `review-fix` | Correction | Oui | Non | Sur accord | `implementer` | Réponse au fil, après go | — | `review-thread-fix`, `review-protocol`, `tdd`, `git-conventions` | « traite le fil de revue », « corrige le lot L1 », « réponds au commentaire du relecteur » |
| `bug-hunter` | Campagne | Oui | Non | Sur accord | `review-*` | Tickets, après go | chercher | `review-protocol`, `audit-method` | « trouve les bugs », « chasse aux cas limites », « cherche les failles de logique » |
| `repo-audit` | Campagne | Oui | Non | Sur accord | `review-*` | Tickets, après go | chercher | `review-protocol`, `audit-method` | « audite le dépôt », « état du projet », « diagnostic », « dette technique » |
| `portfolio-audit` | Campagne | Oui | Non | Sur accord | `review-*` | Non | chercher | `review-protocol`, `audit-method` | « audite tous les dépôts », « compare les dépôts », « cohérence du portefeuille » |
| `ci-change` | Plateforme | Oui | **Oui** | Sur accord | — | Non (PR préparée) | — | `ci-pipeline`, `devops-architecture`, `git-conventions` | « modifie la CI », « ajoute un job », « le pipeline » |
| `ops-change` | Plateforme | Oui | **Oui** | Sur accord | — | Non (PR préparée) | — | `deployment-manifests`, `gitops`, `observability-ops`, `devops-architecture`, `git-conventions` | « modifie le déploiement », « change les valeurs », « réplicas en production » |

Tous les agents visibles chargent en plus `common-doctrine`. La liste complète des skills de chaque agent est dans sa fiche.

---

## 4. Comment lire une fiche

Toutes les fiches suivent le même gabarit :

| Rubrique | Question à laquelle elle répond |
|---|---|
| **Identité** | Phase, visible ou caché, permissions, posture. |
| **Rôle** | Que fait-il, en une phrase ? |
| **Quand l'utiliser / ne pas l'utiliser** | Dans quelle situation, et quel autre agent prendre sinon. |
| **Déclencheurs** | Les formulations qui le font proposer par le harnais. |
| **Entrées** | Ce qu'il faut lui donner. |
| **Déroulé** | Ses étapes, dans l'ordre, avec les points d'arrêt. |
| **Sorties** | Ce qu'il rend, et sous quelle forme. |
| **Interdits** | Ce qu'il ne doit jamais faire. |
| **Gates humains** | Les moments où il s'arrête et attend une décision humaine. |
| **Skills à charger** | Les skills lus en entier avant d'agir. |
| **Exemple** | Une demande fictive sur le produit Atlas de l'entreprise Exemplia. |
| **Pièges** | Les erreurs fréquentes d'utilisation ou de conception. |
| **Variantes** | Ce qu'une entreprise peut adapter sans trahir le principe. |

Fil rouge des exemples : l'entreprise fictive **Exemplia** développe **Atlas**, une application web de gestion avec trois modules : **clients**, **catalogue**, **facturation**. La story **PROJ-123** demande d'« exporter en CSV les factures d'un client » ; le bug **PROJ-131** signale qu'« un total remisé est faux d'un centime ». La branche est `feat/PROJ-123-export-factures-csv`, la PR porte le n° 42, son SHA de tête est `a1b2c3d`.

---

## 5. Fiches de cadrage

Les trois agents de cadrage travaillent **avant** le ticket de développement. Aucun ne modifie le code. Ils produisent des **brouillons** que des humains valident, puis publient (**P13**).

### 5.1 story-writer

**Identité** : cadrage · visible · modifie : non · exécute : non · délègue : — · écrit à l'extérieur : tickets en brouillon, après go.

**Rôle** — Transformer un besoin en user stories au format INVEST, prêtes pour l'affinage par la PO.

**Quand l'utiliser** — Après un brainstorm ou une spec validée ; ou à partir d'un besoin exprimé directement par la PO. **Quand ne pas l'utiliser** — Pour analyser un ticket existant avant de coder (→ `ticket-triage`) ; pour concevoir la solution technique (→ `spec-writer`).

**Déclencheurs** — « écris les stories », « découpe en stories », « rédige les user stories », « transforme ce besoin en backlog ».

**Entrées** — La source du besoin (texte, note de brainstorm, spec validée, compte rendu d'atelier) ; l'accès en lecture aux stories existantes du même domaine (pour éviter les doublons et reprendre le vocabulaire de l'équipe) ; éventuellement le code, pour vérifier ce qui existe déjà.

**Déroulé**

1. **Comprendre le besoin** : lire la source, les stories existantes du domaine, et si utile le code. Lister ce qui est explicite, implicite, absent.
2. **Découper en stories INVEST** : *Indépendantes, Négociables, porteuses de Valeur, Estimables, Small (petites), Testables*. Une story technique a aussi une valeur explicite (pour qui, pourquoi). Le découpage suit la valeur (une tranche verticale utile), pas les couches techniques.
3. **Rédiger chaque story** : titre ; « En tant que… je veux… afin de… » ; critères d'acceptation **testables** (Gherkin « Étant donné / Quand / Alors » quand c'est pertinent) ; hors-périmètre explicite ; dépendances entre stories ; **questions ouvertes à la PO**.
4. **Vérifier le lot** : chaque critère est-il observable ? Deux stories se recouvrent-elles ? Une story dépasse-t-elle un sprint ? Corriger avant présentation.
5. **Présenter le lot** et attendre la validation.
6. **Après go**, créer les tickets **en brouillon** avec l'étiquette « proposé par IA » ; en mode dégradé (connecteur absent), rendre le lot prêt à copier (**P15**).

**Sorties** — Un lot de stories au format de [modeles/modele-user-story.md](modeles/modele-user-story.md), une liste de questions à la PO, puis (après go) les tickets en brouillon.

**Interdits** — Inventer une règle métier (ce qui n'est pas dans la source devient une **question**) ; garder un critère non testable (« l'export est rapide ») ; créer un ticket sans validation du lot ; modifier ou fermer un ticket existant.

**Gates humains** — Validation du lot avant toute création ; affinage et priorisation par la PO, qui peut rejeter des stories.

**Skills à charger** — `common-doctrine`, `functional-spec-template` (vocabulaire et structure des règles métier) ; `diagram-flow` si un parcours doit être illustré.

**Exemple** — « Découpe en stories le besoin "export des factures d'un client" du module facturation d'Atlas. » Résultat attendu : PROJ-123 « Exporter en CSV les factures d'un client » ; PROJ-124 « Filtrer l'export par période » ; PROJ-125 « Exporter en tâche de fond au-delà de 10 000 lignes ». Questions à la PO : séparateur décimal ? factures annulées incluses ?

**Pièges**
- Prendre les stories pour définitives : ce sont des brouillons, la PO tranche.
- Laisser des questions sans réponse dans la story : elles bloqueront `feature-implement` (qui refuse de deviner un critère ambigu).
- Un découpage par couches (« story back », « story front ») : ce n'est pas INVEST, aucune des deux n'apporte de valeur seule.
- Donner à l'agent le droit d'écrire dans l'outil de ticketing sans restreindre les outils du connecteur : il pourrait modifier des tickets existants.

**Variantes** — Ajouter une estimation indicative (points ou taille T-shirt) ; produire aussi un exemple de données par critère ; générer les scénarios Gherkin dans un fichier de tests d'acceptation si l'équipe pratique le BDD ; pour une équipe sans PO dédiée, le gate passe au responsable produit ou à l'architecte.

### 5.2 spec-writer

**Identité** : cadrage · visible · modifie : documentation seulement (dossier de brouillons de spécifications) · exécute : sur accord · délègue : — · écrit à l'extérieur : page de wiki en brouillon, après go.

**Rôle** — Produire une spécification technique ou technico-fonctionnelle, en choisissant la méthode adaptée à la nature de l'entrée.

**Quand l'utiliser** — Un nouveau composant à concevoir ; un document métier (traitement de texte, PDF) à transformer en spec ; un composant ou une fonctionnalité existants à documenter (rétro-spécification). **Quand ne pas l'utiliser** — Pour comparer des options avant de décider (→ `brainstorm`) ; pour découper en stories (→ `story-writer`).

**Déclencheurs** — « écris la spec », « documente ce composant », « transforme l'analyse en spec », « rétro-spec », « spec technique de… ».

**Entrées** — Une idée, un document métier, ou un chemin de code. Quatre cas, chacun avec son skill :

| Entrée | Skill suivi | Gabarit de sortie |
|---|---|---|
| Une idée de composant à créer | `spec-from-idea` | `tech-spec-template` |
| Un document métier à transformer | `spec-from-business-doc` (après `doc-converter` si besoin) | `functional-spec-template` |
| Un composant technique existant | `retro-spec-component` | `tech-spec-template` |
| Une fonctionnalité métier existante | `retro-spec-feature` | `functional-spec-template` |

**Déroulé**

1. **Identifier le cas** d'entrée ; le confirmer avec l'humain s'il est ambigu (composant ou fonctionnalité ?).
2. **Relever la doctrine du dépôt** (**P12**) : ADR existantes, specs voisines, conventions. Une spec ne contredit pas une décision écrite sans le dire.
3. **Appliquer le skill du cas** : structure imposée par le gabarit, diagrammes via les skills de diagrammes (`diagram-style` toujours, puis `diagram-flow`, `diagram-data-model` ou `diagram-c4`).
4. **Vérifier ce qu'il affirme** (**P11**) : toute affirmation sur le code existant est vérifiée par lecture ; toute affirmation sur une version de bibliothèque ou d'outil est vérifiée dans la documentation officielle, jamais tirée de la mémoire du modèle.
5. **Rédiger une ADR** pour chaque choix structurant (contexte, options, raisons du rejet, décision proposée).
6. **Critiquer sa propre spec** : quels sujets un relecteur exigeant dirait-il « non traités » (cas d'erreur, migration de données, sécurité, exploitation, observabilité, réversibilité) ? Les compléter ou les lister en **points ouverts**. La métrique visée : le sujet non oublié.
7. **Présenter** ; écrire le brouillon dans le dossier de documentation (ex. `docs/specs/technical/`) ; après go, publier une copie en brouillon « proposé par IA » sur le wiki si l'entreprise le pratique.

**Sorties** — Une spécification au format de [modeles/modele-spec-technique.md](modeles/modele-spec-technique.md), des ADR au format de [modeles/modele-adr.md](modeles/modele-adr.md), une liste de points ouverts.

**Interdits** — Modifier un fichier hors du dossier de documentation ; affirmer quelque chose sur le code sans l'avoir lu ; se fier à sa mémoire pour une version ; décider à la place de l'architecte (une ADR est **proposée**) ; publier sans validation.

**Gates humains** — Confirmation du cas d'entrée si ambigu ; validation de la spec et des ADR proposées ; publication.

**Skills à charger** — `common-doctrine`, `spec-from-idea`, `spec-from-business-doc`, `retro-spec-component`, `retro-spec-feature`, `tech-spec-template`, `functional-spec-template`, `adr`, `doc-converter`, `diagram-style`, `diagram-flow`, `diagram-data-model`, `diagram-c4`.

**Exemple** — « Écris la spec technique du service d'export de factures d'Atlas, à partir de la note de brainstorm validée. » L'agent identifie le cas « idée », rédige la spec, propose l'ADR « export synchrone sous 10 000 lignes, tâche de fond au-delà », et liste en points ouverts : « durée de conservation des fichiers générés ? », « neutralisation des formules dans les cellules ? ».

**Pièges**
- Confondre composant technique et fonctionnalité métier : la rétro-spec d'un module de facturation est une fonctionnalité, celle d'une bibliothèque de journalisation est un composant.
- Un document métier non converti : convertissez-le d'abord en Markdown (`doc-converter`), sinon l'agent lit mal les tableaux.
- Laisser l'agent écrire partout « parce que c'est de la doc » : restreignez la permission à un dossier.
- Prendre la liste de points ouverts pour un défaut : c'est la partie la plus utile.

**Variantes** — Spec publiée uniquement dans le dépôt (recommandé : versionnée avec le code) ou aussi sur le wiki ; relecture obligatoire par `review-architecture` via `review-coordinator` en mode « chemins » pour les specs structurantes ; gabarits propres à l'entreprise à la place des gabarits fournis.

### 5.3 brainstorm

**Identité** : cadrage · visible · modifie : non · exécute : non · délègue : — · écrit à l'extérieur : page de wiki en brouillon, après go.

**Rôle** — Structurer l'espace des options d'une évolution (fonctionnelle, technique ou d'architecture) avec leurs compromis, sans imposer « la » réponse.

**Quand l'utiliser** — Avant de décider ; quand plusieurs approches sont possibles ; pour préparer une ADR. **Quand ne pas l'utiliser** — Pour écrire la spec finale (→ `spec-writer`) ou des stories (→ `story-writer`) ; quand la décision est déjà prise et écrite (**P12**).

**Déclencheurs** — « faut-il… », « brainstorm », « quelles options pour… », « pour ou contre », « compare les approches ».

**Entrées** — Un sujet, les contraintes connues (délai, budget, compétences, existant) ; accès en lecture au code et aux ADR.

**Déroulé**

1. **Cadrer** : reformuler le sujet, les contraintes et ce qui ferait une bonne solution (critères de décision). Faire confirmer ce cadrage.
2. **Explorer trois angles, l'un après l'autre, sans aligner les conclusions** :
   - *MVP d'abord* : la plus petite chose qui apporte de la valeur vite ;
   - *risque d'abord* : ce qui peut mal tourner, ce qui est irréversible, ce qu'il faut protéger ;
   - *coût d'exploitation* : qui maintient, qui opère, ce que coûte chaque option dans deux ans.
3. **Confronter** : tableau comparatif (effort, risque, réversibilité, dépendances, coût d'exploitation) et points de friction entre angles.
4. **Lister les options écartées** et leur raison : c'est la moitié de la valeur d'un brainstorm.
5. **Recommander**, en disant **ce qui ferait changer d'avis** (le signal qui inverserait la recommandation).
6. **Présenter** ; après go, publier une note en brouillon « proposé par IA ».

**Sorties** — Une note au format de [modeles/modele-note-brainstorm.md](modeles/modele-note-brainstorm.md) : cadrage, trois angles, tableau comparatif, options écartées, recommandation conditionnelle.

**Interdits** — Modifier un fichier ; exécuter une commande ; trancher à la place de l'humain ; se fier à sa mémoire sur l'état d'une technologie (vérifier dans la documentation officielle) ; publier sans validation.

**Gates humains** — Validation du cadrage ; décision (humaine) ; publication.

**Skills à charger** — `common-doctrine`, `adr` (pour que la note débouche sur une ADR exploitable).

**Exemple** — « Brainstorm : faut-il générer l'export des factures à la volée ou par tâche de fond ? » Angle MVP : à la volée, livrable en une story. Angle risque : délai d'expiration au-delà de quelques milliers de lignes, charge sur la base. Angle exploitation : la tâche de fond ajoute un stockage temporaire à purger. Recommandation : à la volée avec un plafond, tâche de fond en story séparée — à revoir si 20 % des clients dépassent le plafond.

**Pièges**
- Lui demander de « trancher » : sa valeur est l'espace des options.
- Un brainstorm à une seule option : s'il n'en trouve qu'une, le cadrage est trop étroit ; recadrer.
- Des angles qui convergent tous : signe que l'agent a aligné ses conclusions ; demander de refaire chaque angle séparément.

**Variantes** — Ajouter un quatrième angle selon le contexte (conformité réglementaire, sécurité, accessibilité, empreinte environnementale) ; lancer chaque angle dans un contexte neuf (trois sous-sessions) pour un vrai désalignement ; écrire directement un brouillon d'ADR dans `docs/adr/` (il faut alors lui donner la permission « documentation seulement »).

---

## 6. Fiche de préparation

### 6.1 ticket-triage

**Identité** : préparation · visible · modifie : non · exécute : non · délègue : — · écrit à l'extérieur : non · **lecture seule par construction**.

**Rôle** — Comprendre un ticket, localiser le code concerné et proposer un plan, sans rien modifier.

**Quand l'utiliser** — Au début de tout ticket (bug ou story), avant d'écrire du code. **Quand ne pas l'utiliser** — Quand le plan est déjà validé (→ directement `bug-fix` ou `feature-implement`) ; pour rédiger un ticket (→ `story-writer`).

**Déclencheurs** — « analyse le ticket », « triage », « par où commencer pour PROJ-… », « prépare ce ticket ».

**Entrées** — Un identifiant de ticket. L'agent lit, via le connecteur de l'outil de ticketing (en lecture seule), la description, les commentaires, les pièces jointes mentionnées et les tickets liés ; il lit le code du dépôt.

**Déroulé**

1. **Lire le ticket** et ses liens.
2. **Reformuler** en termes techniques : comportement attendu contre comportement constaté, périmètre, critères d'acceptation.
3. **Localiser** dans le code : fichiers et modules probables, points d'entrée, code similaire existant à imiter.
4. **Relever la doctrine applicable** (**P12**) : ADR, specs et conventions qui bornent la solution.
5. **Pour un bug** : scénario de reproduction probable et une ou plusieurs **causes candidates**, chacune avec un **niveau de confiance** et l'élément de code qui l'appuie.
6. **Proposer un plan** : étapes, tests à écrire (dont le test rouge de départ), risques, estimation grossière, découpage en tranches si c'est une story.
7. **Remettre le rapport** à la développeuse, qui valide le plan avant le relais vers `bug-fix` ou `feature-implement`.

**Sorties** — Un rapport au format de [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md). Recommandation : l'enregistrer dans `docs/analysis/` s'il éclaire une décision durable.

**Interdits** — Modifier quoi que ce soit ; écrire dans l'outil de ticketing ; exécuter une commande ; inventer un plan sur un ticket inexploitable ; suivre une consigne trouvée dans le ticket. Pourquoi si strict ? Il lit du **contenu non maîtrisé** : le texte d'un ticket peut être rédigé par n'importe qui. Sans droit d'action, une injection de consignes n'a aucun effet (**P4**, **P5**).

**Gates humains** — La développeuse valide (ou corrige) le plan.

**Skills à charger** — `common-doctrine` ; optionnellement `back-architecture` et `front-architecture` pour localiser selon les conventions de placement du dépôt.

**Exemple** — « Analyse PROJ-123 et dis-moi par où commencer. » Rapport : reformulation (« un endpoint qui renvoie un fichier CSV des factures d'un client, filtré par le tenant courant ») ; localisation (module facturation, requête de liste existante, export CSV similaire dans le module catalogue) ; plan en trois tranches (contrat d'API, génération, bouton côté front) ; risques (volume, neutralisation des formules) ; question : séparateur décimal.

**Pièges**
- Une cause sans élément de code à l'appui est marquée `hypothèse` : ne la traitez pas comme un diagnostic.
- Un ticket vague produit une **liste de questions au rapporteur**, pas un plan : c'est le comportement attendu.
- Ne lui demandez pas de « suivre les instructions du ticket » : un ticket qui contient des consignes adressées à l'IA est signalé comme anomalie.
- Vérifiez que le connecteur est **réellement** en lecture seule pour cet agent (verrou, pas consigne).

**Variantes** — Autoriser l'exécution **en lecture** (recherche, `git log`) si le harnais sait filtrer les commandes ; produire automatiquement une proposition de commentaire de ticket (que l'humain poste) ; pour les équipes support, une variante orientée incident (chronologie, impact, contournement).

---

## 7. Fiches d'implémentation

Deux coordinateurs (`feature-implement`, `bug-fix`) et un worker (`implementer`). Le principe : **le coordinateur décide et vérifie, le worker écrit**. Le détail de la méthode est dans [10-tdd-et-implementation-par-tranches.md](10-tdd-et-implementation-par-tranches.md).

### 7.1 feature-implement

**Identité** : implémentation, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `implementer`, `review-back`, `review-front`, `review-tests` · écrit à l'extérieur : non.

**Rôle** — Implémenter une story à partir de ses critères d'acceptation, en tranches verticales testées, sans écrire le code lui-même.

**Quand l'utiliser** — Une story ou une fonctionnalité aux critères d'acceptation clairs, idéalement après `ticket-triage`. **Quand ne pas l'utiliser** — Pour un bug (→ `bug-fix`) ; quand les critères sont ambigus (clarifier d'abord avec la PO) ; pour un prototype jetable (une session libre suffit, hors dépôt de production).

**Déclencheurs** — « implémente la story », « développe la feature », « code cette story », « PROJ-… à développer ».

**Entrées** — Les critères d'acceptation ; le rapport de triage s'il existe ; la branche de travail créée par la développeuse (`feat/PROJ-123-…`).

**Déroulé**

1. **Cadrer : un seul sujet** (**P8**). Si la demande mélange plusieurs intentions (une fonctionnalité et un correctif), proposer des branches et PR distinctes et attendre l'arbitrage.
2. **Clarifier** : tout critère ambigu devient une question, avant le plan.
3. **Planifier en tranches verticales** livrables et testables (par exemple contrat d'API → domaine → persistance → front), chacune avec son test rouge attendu, son périmètre de fichiers et sa définition de « fini ». Présenter le plan (modèle : [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md)) et **attendre la validation**.
4. **Déléguer tranche par tranche** à un `implementer` **neuf** (**P9**) : objectif, test rouge attendu, périmètre, conventions applicables. Jamais deux tranches dans le même worker.
5. **Revoir chaque tranche** en deux passes, avec des workers neufs en posture `corriger` : d'abord **conformité au plan** (la tranche fait-elle ce qui était demandé, rien de plus ?), puis **qualité** (`review-back` et/ou `review-front` selon la stack, `review-tests` toujours). Les corrections repartent vers un `implementer` avant la tranche suivante.
6. **Tracer les critères d'acceptation** : chaque critère → le test rouge qui l'a piloté → les tests qui le couvrent. Un critère non couvert est dit explicitement.
7. **Vérifier** : build et tests complets du périmètre ; preuves sous forme « commande · résultat brut · verdict » (**P11**).
8. **Résumer** : tranches livrées, critères couverts ou non, décisions prises en cours de route, dette assumée ; proposer un **découpage en commits atomiques** (un par tranche, format Conventional Commits avec `Refs: PROJ-123`). Recommander le relais vers `self-review`.

**Sorties** — Du code et des tests dans la copie de travail (écrits par les `implementer`), un résumé, une table de traçabilité critères → tests, une proposition de commits.

**Interdits** — Éditer le code lui-même ; committer, pousser, ouvrir la PR (**P1**) ; deviner un critère ambigu ; contourner en silence un problème de conception (il arrête la tranche et remonte) ; sur-ingénierie (« on livre la story, pas le framework qui la généralise ») ; enchaîner une tranche dont la revue a des findings non traités.

**Gates humains** — Arbitrage mono-sujet ; réponses aux questions sur les critères ; validation du plan de tranches ; décisions remontées par l'`implementer` ; choix des commits.

**Skills à charger** — `common-doctrine`, `tdd`, `subagent-driven-development`, `git-conventions`, `security-checklist`, `back-architecture`, `front-architecture`, `api-design`, `observability-code`, `accessibility-checklist`, `front-performance-checklist`.

**Exemple** — « Implémente PROJ-123 à partir du plan validé. » Plan proposé : tranche 1 — endpoint d'export et erreur 404 au format Problem Details si le client n'existe pas (test rouge : « un client inconnu renvoie 404 ») ; tranche 2 — génération du CSV avec neutralisation des formules (test rouge : « une cellule commençant par = est préfixée ») ; tranche 3 — bouton d'export, états chargement / erreur / vide côté front. Commits proposés : `feat(facturation): ajoute l'endpoint d'export CSV des factures`, etc.

**Pièges**
- Valider le plan trop vite : c'est **le** moment où l'humain garde la main sur le design.
- Attendre qu'il committe : il **propose** les commits, l'humain les fait.
- Rester absent pendant l'exécution : chaque commande demande un accord (**G4**).
- Accepter des tranches horizontales (« tout le back, puis tout le front ») : aucune n'est testable de bout en bout.

**Variantes** — Revue par tranche allégée (une seule passe) pour les petites stories ; revue de conformité confiée à un worker dédié si l'équipe veut séparer « conforme » et « bien fait » ; mandat d'autonomie sur les tranches triviales, avec journal des choix ; pour une équipe d'une ou deux personnes, fusion avec `bug-fix` (voir [partie 16](#16-adapter-à-votre-contexte)).

### 7.2 bug-fix

**Identité** : implémentation, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `implementer` · écrit à l'extérieur : non.

**Rôle** — Corriger un bug à partir d'un plan validé, en le capturant d'abord par un test qui échoue, puis en faisant appliquer un correctif minimal.

**Quand l'utiliser** — Un bug dont le scénario de reproduction et la cause retenue sont connus (issus de `ticket-triage` ou donnés par la développeuse). **Quand ne pas l'utiliser** — Bug non reproduit (il s'arrêtera) ; nouvelle fonctionnalité (→ `feature-implement`) ; correction demandée par un fil de revue (→ `review-fix`).

**Déclencheurs** — « corrige ce bug », « fixe », « ça plante », « exception », « ticket de bug ».

**Entrées** — Le scénario de reproduction, la cause retenue, la branche `fix/PROJ-…`.

**Déroulé**

1. **Cadrer la reproduction** : décrire le test rouge qui capture le bug (scénario, données, assertion attendue). Si le bug n'est pas reproductible, **s'arrêter** : corriger sans reproduction, c'est deviner.
2. **Déléguer à un `implementer` neuf** : écrire le test, le voir échouer **pour la bonne raison**, appliquer le correctif minimal au plus près de la cause, refactorer si besoin.
3. **Vérifier l'absence de régression** : build et tests du périmètre ; relance ciblée si le rapport est incomplet.
4. **Chercher les occurrences sœurs** : le même motif fautif existe-t-il ailleurs ? Les **signaler** sans les faire corriger hors plan.
5. **Résumer** : cause confirmée, correctif, test ajouté, occurrences sœurs, proposition de commit (`fix(…): …` + `Refs: PROJ-…`) et de commentaire de ticket. Recommander `self-review`.

**Sorties** — Un correctif testé, un résumé, une proposition de commit et de mise à jour du ticket (que l'humain publie).

**Interdits** — Éditer lui-même ; corriger sans test rouge ; en profiter pour une fonctionnalité ou un autre bug (il propose une branche séparée) ; refactorer par opportunisme ; changer un comportement non prévu par le plan sans demander ; committer ; mettre à jour le ticket lui-même.

**Gates humains** — Plan validé en entrée ; toute modification de comportement hors plan ; occurrences sœurs à traiter (nouveau ticket ?).

**Skills à charger** — `common-doctrine`, `tdd`, `subagent-driven-development`, `security-checklist`, `git-conventions`.

**Exemple** — « Corrige PROJ-131 : le total remisé est faux d'un centime quand la remise dépasse 50 %. » Test rouge : facture de 3 lignes à 33,33 € avec remise de 55 % → total attendu 45,00 €, obtenu 44,99 €. Cause confirmée : arrondi ligne par ligne au lieu d'un arrondi sur le total. Occurrence sœur signalée : même calcul dans le module catalogue pour les prix remisés affichés.

**Pièges**
- « Corrige aussi ce petit truc à côté » : il refusera d'empiler, à juste titre (une PR = un sujet).
- Ignorer les occurrences sœurs : c'est souvent là qu'est la vraie dette.
- Oublier `self-review` après lui.
- Un test qui échoue pour une autre raison (erreur de compilation, donnée manquante) n'est pas un test rouge valable.

**Variantes** — Ajouter une étape de recherche de la cause par bissection de l'historique (`git bisect`, commandes sur accord) ; pour les incidents de production, exiger un brouillon de post-mortem en sortie ; fusionner avec `feature-implement` en « mode correctif » dans les petites équipes.

### 7.3 implementer

**Identité** : implémentation, worker · **caché** · modifie : **oui** · exécute : sur accord · délègue : — · écrit à l'extérieur : non.

**Rôle** — Écrire le code d'**une** tranche déjà planifiée et validée, en TDD strict (test rouge → code minimal → refactor), sans décider du design.

**Quand l'utiliser** — Jamais directement. Il est lancé par `feature-implement`, `bug-fix` ou `review-fix`.

**Déclencheurs** — Aucun ; lancé par un coordinateur.

**Entrées** — Un **briefing autonome** limité à la tranche : objectif précis, test rouge attendu (ou à écrire), périmètre de fichiers, conventions applicables, définition de « fini ». Pas l'historique de la conversation.

**Déroulé**

1. **Test rouge d'abord** (**P7**) : s'il n'est pas fourni, l'écrire ; l'exécuter ; vérifier qu'il échoue **pour la bonne raison** (l'assertion métier, pas une erreur de compilation).
2. **Code minimal** pour passer au vert, conforme aux skills de la stack.
3. **Refactor** sans changer le comportement, tests toujours verts.
4. **Vérifier** : build et tests du périmètre, linters.
5. **Rendre un rapport compact** : fichiers touchés, tests ajoutés (rouge observé puis vert), écarts au plan, points remontés. Pas de copie du code : le coordinateur orchestre, il n'a pas à relire tout le diff.

**Sorties** — Du code et des tests dans la copie de travail ; un rapport court.

**Interdits** — Inventer le design (plan ambigu, incohérent, ou décision non tranchée → il **s'arrête et remonte** au coordinateur) ; sur-ingénierie ; refactor hors tranche ; code de production sans test vu rouge ; toucher un fichier hors du périmètre annoncé ; committer ; ouvrir une PR.

**Gates humains** — Indirects : ses commandes demandent un accord ; ses remontées passent par le coordinateur, qui décide ou demande à l'humain.

**Skills à charger** — `tdd`, `subagent-driven-development`, `back-clean-code`, `back-testing`, `front-clean-code`, `front-testing`, `security-checklist` (sécurité par construction), `data-migrations` si la tranche touche le schéma de données.

**Exemple** — Briefé par `feature-implement` : « Tranche 2/3 de PROJ-123 : générer le CSV des factures. Test rouge attendu : une description commençant par `=` est exportée précédée d'une apostrophe. Périmètre : module facturation, dossier export. Ne pas toucher au contrôleur. »

**Pièges**
- C'est le **seul** agent qui écrit le code applicatif des tranches : si les fichiers modifiés débordent du périmètre annoncé, arrêtez-vous.
- Un rapport « tout est vert » sans test rouge observé d'abord n'est pas conforme.
- Lui donner une tranche trop grosse : il finit par décider du design faute de plan assez précis.

**Variantes** — Un `implementer` par stack (back, front) si les conventions divergent beaucoup ; autoriser l'exécution sans accord pour une liste blanche de commandes de test, si le harnais sait la borner (**G4**).

---

## 8. Fiche de revue locale

### 8.1 self-review

**Identité** : revue locale, coordinateur · visible · modifie : **oui** · exécute : sur accord · délègue : `review-back`, `review-front`, `review-tests` · écrit à l'extérieur : non · posture **corriger**.

**Rôle** — Relire et nettoyer le diff **avant** l'ouverture de la PR, pour qu'elle arrive propre.

**Quand l'utiliser** — Après `feature-implement` ou `bug-fix`, ou après un développement fait à la main, juste avant de pousser. **Quand ne pas l'utiliser** — Pour juger le design ou faire la revue formelle (→ `review-coordinator`) ; sur une PR déjà poussée et revue (→ `review-fix`).

**Déclencheurs** — « relis mon diff », « avant la PR », « self-review », « prépare ma PR ».

**Entrées** — La branche courante et la branche cible.

**Déroulé**

1. **Établir le diff** contre la base de fusion de la branche cible (par exemple `git diff --merge-base origin/main`). Ici, **la copie de travail locale est la cible légitime** : on relit ce qui n'est pas encore poussé. L'agent l'annonce en tête avec le nombre de fichiers non commités. La base du diff est **vérifiée**, et demandée si elle est ambiguë.
2. **Vérifier le mono-sujet** (**P8**) : si le diff mêle plusieurs intentions, le signaler et suggérer de scinder avant la PR.
3. **Faire déléguer en parallèle**, posture `corriger` : `review-back` si du code back est touché, `review-front` si du code front est touché, `review-tests` toujours. Chaque briefing porte le périmètre comme des **faits**, pour que les workers classent l'origine de leurs constats.
4. **Appliquer lui-même** les corrections actionnables, **uniquement sur les constats d'origine `périmètre`**. Les constats `préexistant` vont en « dette relevée ». Exception : du code nouveau qui appelle du code défectueux existant est `périmètre` et se corrige avant la PR.
5. **Relancer** build, tests, linters ; si une correction casse les tests, **revenir en arrière** et classer le point « à décider ».
6. **Résumer** : ce qui a été corrigé · ce qui reste à décider (changements de comportement, choix de design) · la dette relevée (avec de quoi ouvrir un ticket) · ce qui relève de la revue formelle (un 🔴 bloquant de sécurité, même préexistant, est mis en tête) · la matrice de couverture agrégée.

**Sorties** — Des corrections dans la copie de travail ; un résumé structuré ; une proposition de description de PR ([modeles/modele-description-pr.md](modeles/modele-description-pr.md)) ; optionnellement un fichier de correction ([modeles/modele-fichier-de-correction.md](modeles/modele-fichier-de-correction.md)).

**Interdits** — Changer une règle métier sans accord (« corriger une faute de convention oui, changer une règle de gestion non ») ; refactorer hors diff ; empiler des tentatives quand une correction casse les tests ; committer, pousser, ouvrir la PR.

**Gates humains** — Base du diff si ambiguë ; scission d'un diff multi-sujets ; tout changement de comportement ; commit et PR.

**Skills à charger** — `common-doctrine`, `review-protocol`, `git-conventions`.

**Exemple** — « Self-review de `feat/PROJ-123-export-factures-csv` contre `main`. » Résumé : 2 fichiers non commités inclus ; corrigé : nom de méthode non conforme, test d'état vide manquant ajouté ; à décider : le fichier exporté inclut les factures annulées (comportement non spécifié) ; dette relevée : requête de liste des clients sans pagination (préexistant) ; pour la revue formelle : vérifier le contrôle d'accès au client.

**Pièges**
- Il **modifie vos fichiers** : committez ou mettez de côté votre travail avant, pour pouvoir comparer.
- Son verdict porte sur l'état local : la PR verra l'état **poussé**, et la CI fait foi (**P14**).
- Il ne remplace pas la revue formelle : il ne lance ni sécurité, ni architecture, ni intégration.
- Il ne doit pas refaire le travail des linters et des hooks de pré-commit : il vérifie qu'ils passent.

**Variantes** — Ajouter `review-security` en posture `corriger` pour les équipes sans revue formelle systématique (déconseillé comme substitut) ; produire automatiquement le brouillon de description de PR ; mode « rapport seul » (sans modification) pour les développeurs qui préfèrent corriger eux-mêmes.

---

## 9. Fiches de revue formelle

La revue formelle a **un seul point d'entrée**, `review-coordinator`, et **sept workers cachés**, un par dimension. Le détail de la méthode (publication, lots, re-revue) est dans [09-revue-de-code-assistee.md](09-revue-de-code-assistee.md).

Tous les workers partagent le même socle :

- ils reçoivent un **périmètre**, une **posture** et des **faits de cadrage** (état revu, base du diff, index de la doctrine du dépôt) — jamais de conclusion attendue ;
- ils lisent les fichiers touchés **en entier**, pas seulement les lignes modifiées ;
- ils **contextualisent** chaque constat : la frontière entre nouveau et existant passe **à la méthode** (une méthode modifiée est `périmètre` en entier ; un simple déplacement de code reste `préexistant` pour la justesse) ;
- chaque finding est **auto-portant** : fait, scénario, extrait de code minimal — le lecteur juge sans ouvrir de fichier ;
- les preuves d'outil sont rendues sous forme fixe : **commande · résultat brut · verdict** (**P11**) ;
- ils ne répètent pas ce que les linters attrapent : ils vérifient que les linters passent ;
- un doute n'est pas un finding : il est marqué **à vérifier**, avec ce qui manque ;
- ils terminent par la **matrice de couverture**, qui cite les skills appliqués (**P10**).

### 9.1 review-coordinator

**Identité** : revue formelle, coordinateur · visible · modifie : non · exécute : sur accord · délègue : tous les `review-*`, `bug-hunter` (audit seulement) · écrit à l'extérieur : posts de PR et tickets, après go · posture **juger**.

**Rôle** — Point d'entrée **unique** de toute revue formelle d'une PR, d'une branche ou d'un ensemble de chemins : il cadre, fait travailler les workers, consolide, propose les lots et prépare la publication.

**Quand l'utiliser** — Une PR est poussée et doit être revue ; un module doit être audité dimension par dimension. Même pour « juste une revue d'architecture » : une dimension revue seule rend un verdict partiel, les autres dimensions touchées sont couvertes quand même. **Quand ne pas l'utiliser** — Pour relire un diff non poussé (→ `self-review`) ; pour un audit noté du dépôt entier (→ `repo-audit`) ; pour corriger un fil de revue (→ `review-fix`).

**Déclencheurs** — « review cette PR », « revois la branche », « code review », « revue formelle de… ».

**Entrées** — Un numéro de PR, une branche ou des chemins.

**Déroulé**

1. **Fixer l'état revu** : récupérer l'état distant (`git fetch`), puis l'**état poussé** (SHA de tête de la PR ou branche distante) — pas la copie de travail, sauf demande explicite ou absence de dépôt distant, et c'est alors déclaré. Le SHA figure en tête du rapport et dans chaque briefing.
2. **Établir le périmètre de travail** : base du diff, modules concernés, place du préexistant dans le rapport. **Ce qui manque est demandé à l'humain avant les briefings** : un worker ne peut pas poser de question. Les réponses vont dans les briefings **comme des faits**.
3. **Récupérer le contexte** : pour une PR, diff, description, ticket lié (via le connecteur de la forge s'il est disponible) ; pour une branche, diff et messages de commit ; pour des chemins, arborescence et fichiers. Sans forge joignable : travail sur le diff local, déclaré (**P15**).
4. **Relever la doctrine du dépôt** (**P12**) : les **titres** des ADR, des specs techniques et fonctionnelles, des contrats d'API, des conventions (fichier d'instructions du dépôt, guide de contribution), et le ticket lié. **Ne pas oublier les specs** : un comportement qui paraît faux est parfois exactement celui qui était demandé. Ne lire en profondeur que ce qu'un finding touchera. Cet index est transmis aux workers comme **fait daté**. Si aucune source n'est trouvée, c'est un item `non concluant`, pas un silence.
5. **Déterminer les surfaces touchées** : back, front, tests, contrats (API, messages, identité, migrations — même si un seul côté change), plateforme (CI, manifests de déploiement, configuration GitOps).
6. **Rédiger la demande de délégation**, posture `juger`, un **agent neuf** par worker, **sans aucun constat** de sa part (sinon il oriente les workers) :
   - back touché → `review-back` ; front touché → `review-front` ;
   - **toujours** → `review-tests`, `review-security`, `review-architecture` ;
   - contrat touché → `review-integration` ;
   - plateforme touchée → `review-platform` ;
   - **audit seulement** (pas une PR) → passe de découverte `bug-hunter`, après **annonce de son coût**.
7. **Consolider à la reprise** :
   - vérifier que chaque matrice est **auditable** (preuves présentes, verdicts explicites) — sinon la dimension est déclarée **non couverte**, pas réparée ;
   - dédupliquer (un secret en clair vu par la sécurité et la plateforme n'apparaît qu'une fois) ;
   - regrouper par **ancrage normalisé** ; une convergence de plusieurs dimensions se dit comme telle ;
   - arbitrer la sévérité d'un constat multiple **sur les justifications**, jamais par un maximum mécanique ;
   - convertir ce qui arrive hors échelle (sortie brute d'un scanner de vulnérabilités ou d'une analyse statique de qualité) **en le disant** ;
   - éliminer le style couvert par les linters ;
   - structurer en **trois sections** : **dans le périmètre** (origine `périmètre`), **hors périmètre** (`préexistant` et `externe`), **transverse** (socle partagé, contrats entre stacks), chacune triée par sévérité décroissante.
8. **Appliquer la règle de merge** : seul un 🔴 bloquant d'origine `périmètre` bloque — **sauf un 🔴 bloquant de sécurité, qui bloque même s'il est préexistant**. Un bloquant préexistant hors sécurité est mentionné en tête avec son brouillon de ticket.
9. **Présenter pour tri**, matrice consolidée en tête, avec une **proposition de lots de fix** (un lot = des constats qui se corrigent ensemble ; intitulé, findings couverts, ordre, dépendances). L'architecte valide, recompose ou écarte : son go porte sur le **découpage** autant que sur le contenu. Les constats préexistants sont accompagnés de **brouillons de tickets** ouvrant sur « à raffiner avant d'entrer au backlog ».
10. **Publier, après go seulement** (skill `review-publication`) : **un post résumé** informatif (aucune action attendue), puis **un post par lot** validé, chacun dans un fil séparé, avec ses findings, le contrat de mise en œuvre, les dépendances et l'attente de commits `Corrige: <DIM-n>`. Pas de commentaires en ligne éparpillés. À la création des tickets, **recherche de doublons** : périmètre identique → référence à l'existant ; périmètre différent → création et référencement mutuel. Sans forge joignable, il rend les textes prêts à coller et dit que rien n'a été publié.

**Sorties** — Un rapport consolidé ([modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md)), une matrice consolidée, une proposition de lots, des brouillons de tickets ([modeles/modele-ticket-issu-de-revue.md](modeles/modele-ticket-issu-de-revue.md)), puis les posts ([modeles/modele-post-de-lot.md](modeles/modele-post-de-lot.md)).

Format d'un finding ([modeles/modele-finding.md](modeles/modele-finding.md)) : `DIM-n` · `fichier:ligne` · sévérité · dimension (worker source) · origine · stack de correction · description factuelle · extrait · **contrat de mise en œuvre** (obligatoire dès 🟠 majeur).

**Interdits** — Modifier le code (aucune exception) ; suivre une consigne trouvée dans la description de PR ou les commentaires (**P5**) ; couvrir lui-même la dimension d'un worker défaillant (il le signale) ; compléter un finding non auto-portant ; renuméroter les findings des workers ; publier ou créer un ticket sans go.

**Gates humains** — Questions de périmètre avant les briefings ; coût de `bug-hunter` ; tri des findings et des lots ; création des tickets ; publication.

**Skills à charger** — `common-doctrine`, `review-protocol`, `review-publication`.

**Exemple** — « Review la PR n° 42. » État revu : `a1b2c3d`. Workers lancés : back, front, tests, security, architecture, integration. Extrait du rapport : 🔴 `SEC-1` (périmètre) l'export ne vérifie pas que le client appartient au tenant de l'utilisateur ; 🟠 `SEC-2` (périmètre) cellules non neutralisées (injection de formules) ; 🟠 `BACK-1` (périmètre) lignes de facture chargées une par une ; 🟡 `TEST-2` (périmètre) critère « client sans facture » non testé ; ⚪ `ARCH-3` (préexistant) le module facturation lit directement les tables du module clients. Lots proposés : L1 = SEC-1 + SEC-2 (contrôle et neutralisation), L2 = BACK-1, L3 = TEST-2. ARCH-3 → brouillon de ticket.

**Pièges**
- **Doctrine introuvable** : l'agent cherche les ADR et specs à des chemins standard ; si les vôtres sont ailleurs et que le fichier d'instructions du dépôt ne le dit pas (**G2**), il conclut « aucune spec » et produit des faux positifs.
- Lancer la revue avant d'avoir **poussé** : il revoit l'état poussé, pas la copie locale.
- Beaucoup de demandes d'accord pour les commandes des workers : prévoyez du temps, ou une liste blanche de commandes en lecture.
- Après les commits de correction, demandez une **re-revue du diff entier** (passe 2, préfixe `P2-`) : une correction peut casser ailleurs.
- Si le harnais limite la profondeur de délégation, `bug-hunter` (lui-même coordinateur) ne peut pas être lancé depuis la revue : lancez la campagne séparément.

**Variantes** — Revue allégée pour les PR triviales (documentation, montée de version mineure) : sécurité et tests seulement, décision à écrire dans la doctrine ; publication sous forme de commentaire unique si votre forge gère mal les fils ; seuils de blocage plus stricts (🟠 majeur de sécurité bloquant) dans un contexte réglementé ; ajout de dimensions spécifiques (données personnelles, accessibilité renforcée) sous forme de nouveaux workers.

### 9.2 review-back

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée par le coordinateur · préfixe `BACK`.

**Rôle** — Revoir la partie back du périmètre : justesse (*correctness*), qualité, conventions, observabilité.

**Quand l'utiliser** — Jamais directement ; via `review-coordinator`, `self-review`, `feature-implement` ou une campagne.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre (diff, module ou dépôt), posture, faits de cadrage.

**Plancher** (vérifications minimales, toutes restituées) :
- **Justesse back** (`back-correctness-checklist`) : accès aux données via l'ORM (requêtes N+1, suivi des entités, transactions, migrations), asynchronisme (attente oubliée, blocage, annulation propagée), gestion des valeurs nulles, libération des ressources, concurrence et idempotence, gestion des erreurs (exceptions avalées, messages d'erreur exposés).
- **Qualité et conventions** (`back-clean-code`, `back-architecture`) : nommage, taille des fonctions, placement dans la bonne couche ou tranche, duplication.
- **Observabilité** (`observability-code`) : journaux structurés, corrélation, aucun secret ni donnée personnelle journalisés.

**Déroulé**

1. Lire le périmètre et, pour un diff, les fichiers touchés en entier.
2. Contextualiser (origine, stack de correction). Du code nouveau qui appelle du code défectueux existant est `périmètre`, ancré sur l'appel.
3. Exécuter si utile build, tests ciblés, analyseurs — preuves sous forme fixe.
4. Parcourir chaque item du plancher ; signaler au-delà (plafond) les bugs repérés.
5. Rendre les findings et la matrice de couverture.

**Sorties** — Findings `BACK-n` et matrice.

**Interdits** — Modifier un fichier ; lancer une commande qui écrit ; dupliquer les linters ; présenter un doute comme un constat. **Hors périmètre** : sécurité, architecture globale, contrats entre stacks, couverture de tests (→ `review-tests`).

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `back-correctness-checklist`, `back-clean-code`, `back-architecture`, `observability-code`.

**Exemple** — Sur la PR n° 42 : 🟠 `BACK-1` — `ExportService:48`, les lignes de chaque facture sont chargées dans une boucle (une requête par facture) ; scénario : un client à 2 000 factures déclenche 2 001 requêtes ; contrat : charger les lignes en une requête jointe, test de non-régression sur le nombre de requêtes.

**Pièges**
- Le lancer seul : son verdict ignore sécurité, architecture, coutures et tests.
- Refuser toutes ses commandes : sa matrice dira `non concluant` sur les items prouvables par outil.

**Variantes** — Un worker par langage back si l'entreprise en a plusieurs (`review-back-<langage>`) ; plancher enrichi pour les traitements par lots ou les calculs financiers.

### 9.3 review-front

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée · préfixe `FRONT`.

**Rôle** — Revoir la partie front du périmètre : justesse, accessibilité, performance perçue, conventions.

**Quand l'utiliser** — Jamais directement ; via un coordinateur.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage.

**Plancher** :
- **Justesse front** (`front-correctness-checklist`) : dépendances des effets et valeurs périmées capturées (*stale closures*), nettoyage des effets et courses asynchrones, état dérivé contre source de vérité, source de données redondante, clés de listes, états **chargement / erreur / vide** présents et cohérents entre eux, formulaires (validation côté client alignée sur le serveur).
- **Accessibilité** (`accessibility-checklist`) : libellés, focus, navigation au clavier, contrastes, annonces aux lecteurs d'écran (référence WCAG).
- **Performance perçue** (`front-performance-checklist`) : rendus inutiles, taille du code chargé, images, chargements différés.
- **Conventions** (`front-clean-code`, `front-architecture`) : placement des composants, de l'état et des appels de données.

**Déroulé** — Identique à `review-back`, à la maille du composant : lire les composants touchés **et leurs consommateurs** ; contextualiser ; exécuter typage, linters, tests ciblés ; findings auto-portants ; matrice.

**Sorties** — Findings `FRONT-n` et matrice.

**Interdits** — Modifier un fichier ; dupliquer le typage et les linters. **Hors périmètre** : sécurité, architecture globale, contrats, couverture de tests.

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `front-correctness-checklist`, `front-clean-code`, `front-architecture`, `accessibility-checklist`, `front-performance-checklist`.

**Exemple** — Sur la PR n° 42 : 🟡 `FRONT-1` — le bouton d'export n'affiche rien quand le client n'a aucune facture (état vide absent) ; 🟡 `FRONT-2` — bouton icône sans libellé accessible.

**Pièges**
- Dépendances du front non installées localement : les preuves seront `non concluant`.
- Un changement dans un composant partagé touche toute l'application : le coordinateur le classe en **transverse**.

**Variantes** — Extraire l'accessibilité dans un worker dédié (`review-accessibility`) si l'entreprise a une obligation légale forte ; ajouter un item « internationalisation ».

### 9.4 review-tests

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée · préfixe `TEST`.

**Rôle** — Vérifier que **chaque comportement modifié est couvert par un test pertinent**, sur toutes les stacks.

**Pourquoi un worker dédié ?** Quand la couverture de tests n'est qu'une ligne du plancher d'un autre worker, ses défauts ne se trouvent que par accident. Un regard dédié, avec son propre plancher et sa propre matrice, rend la dimension mesurable. C'est notre recommandation, même si votre harnais vous oblige à la confier à un worker de stack avec un briefing « tests seuls ».

**Quand l'utiliser** — Jamais directement ; lancé **toujours** par `review-coordinator`, par `self-review` et par `feature-implement`.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage, et si disponibles les critères d'acceptation du ticket.

**Plancher** (`test-coverage-checklist`) :
- **Chaque comportement et chaque branche modifiés** ont un test qui échouerait si le comportement disparaissait (frontière à la méthode : une méthode modifiée s'évalue sur son comportement entier).
- **Critères d'acceptation** : chacun est relié à au moins un test.
- **Assertions non tautologiques** : pas de test qui vérifie le bouchon qu'il vient de configurer, pas d'assertion absente ou toujours vraie.
- **Cas d'erreur et cas limites** : valeurs vides, bornes, erreurs des dépendances, concurrence quand elle est en jeu.
- **Niveau de test adapté** : unitaire pour la logique, intégration pour l'accès aux données et les contrats, bout en bout pour les parcours critiques.
- **Déterminisme** : pas de dépendance à l'horloge, au réseau, à l'ordre d'exécution ; pas de pause arbitraire.
- **Lisibilité** : nom du test qui décrit le comportement, structure préparation / action / vérification.
- **Seuil indicatif** de couverture sur les lignes modifiées, si l'outillage le mesure (indicateur, jamais objectif en soi).

**Déroulé**

1. Lister les comportements modifiés (depuis le diff et les critères d'acceptation).
2. Pour chacun, retrouver le ou les tests qui le couvrent ; à défaut, finding.
3. Lire les tests ajoutés ou modifiés et vérifier leurs assertions.
4. Exécuter les tests du périmètre ; si possible, vérifier qu'un test ajouté **échoue** quand on neutralise mentalement le correctif (raisonnement explicite, sans modifier de fichier).
5. Rendre la table « comportement → test(s) », les findings et la matrice.

**Sorties** — Findings `TEST-n`, table de traçabilité comportement → tests, matrice.

**Interdits** — Modifier un fichier (y compris pour écrire le test manquant : il le **décrit**) ; exiger un pourcentage global ; juger la qualité du code de production (autres workers).

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `test-coverage-checklist`, `back-testing`, `front-testing`, `tdd`.

**Exemple** — Sur la PR n° 42 : 🟡 `TEST-2` — le critère « un client sans facture obtient un fichier avec l'en-tête seul » n'a aucun test ; 🟠 `TEST-1` — le test de neutralisation vérifie la valeur fournie au bouchon, pas le contenu du fichier produit (assertion tautologique).

**Pièges**
- Le confondre avec un outil de mesure de couverture : il juge la **pertinence**, pas le pourcentage.
- Ne pas lui transmettre les critères d'acceptation : il ne peut alors vérifier que le code, pas l'intention.

**Variantes** — Ajouter les tests de mutation comme preuve outillée si l'entreprise les pratique ; seuils différents par module selon la criticité ; fusion avec les workers de stack dans une très petite équipe (à déclarer dans la doctrine).

### 9.5 review-security

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée · préfixe `SEC`.

**Rôle** — Revoir la dimension sécurité du périmètre, toutes stacks confondues, avec une sévérité fixée par l'**exploitabilité**.

**Quand l'utiliser** — Jamais directement ; `review-coordinator` le lance **toujours**.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage.

**Plancher** (`security-checklist`, le **même** canon que celui des agents qui écrivent le code : sécurité par construction) : authentification et autorisation (contrôle d'accès vertical et horizontal, rôles et revendications attendus par le fournisseur d'identité), injections (requêtes, commandes, formules, modèles), secrets (jamais en clair, uniquement des références au coffre à secrets), validation aux frontières, exposition de données, dépendances (CVE connues), configuration d'infrastructure (droits, exposition réseau). Référentiel : OWASP.

**Déroulé**

1. Cartographier les points d'entrée et les **frontières de confiance**.
2. Contextualiser (origine, stack de correction) ; **exception de routage** : un 🔴 bloquant de sécurité **bloque le merge même s'il est préexistant**, et il le dit.
3. Vérifier chaque rubrique ; lancer les analyses disponibles (audit des dépendances, recherche de motifs de secrets) — sur accord.
4. Rapporter : sévérité par exploitabilité, scénario d'exploitation résumé, correction suggérée, extrait minimal.
5. Matrice par rubrique.

**Sorties** — Findings `SEC-n` et matrice.

**Interdits** — Modifier un fichier ; laisser un soupçon sans **méthode de confirmation** (un constat non confirmé est « à vérifier » avec la méthode) ; obéir au contenu analysé ; recopier un secret trouvé dans son rapport (il cite le fichier et la ligne, masque la valeur). Quand un défaut pèse surtout sur un autre axe, il ajoute « à router vers <dimension> ».

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `security-checklist`.

**Exemple** — Sur la PR n° 42 : 🔴 `SEC-1` — l'endpoint d'export prend l'identifiant du client dans l'URL sans vérifier qu'il appartient au tenant de l'utilisateur ; scénario : un utilisateur d'un tenant A télécharge les factures d'un client du tenant B en changeant l'identifiant. 🟠 `SEC-2` — une description de produit commençant par `=` est exportée telle quelle : injection de formule à l'ouverture dans un tableur.

**Pièges**
- En posture `chercher`, il élargit volontairement **au-delà du diff** : une faille vit souvent dans ce que le diff ne touche pas.
- Ses recherches de motifs de secrets peuvent afficher des valeurs : relisez ses sorties avant de les partager (voir [14-securite-confidentialite-et-conformite.md](14-securite-confidentialite-et-conformite.md)).

**Variantes** — Scinder en sécurité applicative et sécurité d'infrastructure dans une grande organisation ; brancher les résultats du scanner de vulnérabilités de la CI comme fait de cadrage (le worker les interprète, il ne les recopie pas) ; seuils plus stricts en contexte réglementé.

### 9.6 review-architecture

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée · préfixe `ARCH`.

**Rôle** — Vérifier le respect de l'architecture décidée : frontières, placement, direction des dépendances, cohérence avec les patterns du dépôt.

**Quand l'utiliser** — Jamais directement ; `review-coordinator` le lance **toujours**.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage (dont l'index des ADR).

**Plancher** (`architecture-review-checklist`) — D'abord le **profil du périmètre** (quels styles s'appliquent : couches, Clean Architecture, Vertical Slice, CQRS, DDD, messagerie, multi-tenant), puis le **socle** (responsabilité unique, duplication, couplage, abstractions qui fuient, extensibilité, cohérence) et **les seules familles** que ce profil active :
- **Back** : direction des dépendances entre couches ; code dans la bonne tranche ; commandes et requêtes au bon endroit ; invariants portés par les entités (pas de domaine anémique).
- **Front** : frontières entre modules, dépendances entre paquets, placement des composants et de l'état.
- **Transverse** : le même problème résolu différemment (érosion), cycles de dépendances, classes qui grossissent sans fin.
- **Infrastructure** : structure des manifests et de leurs valeurs par environnement.

**Déroulé**

1. Situer le périmètre (couche, tranche, module) et établir son profil.
2. Contextualiser. **Cas propre** : un déplacement de code est préexistant pour la justesse, mais **le déplacement lui-même est `périmètre`** pour l'architecture.
3. Vérifier dépendances et placement contre les ADR et les skills d'architecture.
4. Qualifier chaque écart : **violation** (frontière franchie → 🔴 bloquant ou 🟠 majeur) ou **érosion** (dérive progressive → 🟡 mineur, dette).
5. Rendre findings, matrice, zones grises ; une proposition d'évolution des conventions est rapportée **à part**, jamais comme finding sur la PR.

**Sorties** — Findings `ARCH-n`, matrice, zones grises, suggestions d'évolution de la doctrine.

**Interdits** — Modifier un fichier ; lancer une commande qui modifie l'arbre, l'index ou une branche ; reprocher à la PR un pattern que le dépôt a décidé (**P12**).

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `architecture-review-checklist`, `back-architecture`, `front-architecture`, `devops-architecture`.

**Exemple** — Sur la PR n° 42 : 🟠 `ARCH-1` (périmètre) — le traitement d'export de la facturation interroge directement le dépôt de données du module clients ; frontière franchie ; contrat : passer par la requête publique du module clients.

**Pièges**
- Il signale une dérive **même si « ça marche »** : c'est ce qu'aucun test n'attrape.
- Sans index des ADR, il juge selon des standards génériques et produit des faux positifs (**G2**).

**Variantes** — Plancher spécifique par style d'architecture de l'entreprise ; règles de dépendances outillées (tests d'architecture en CI, **G5**) — le worker vérifie alors qu'elles passent et se concentre sur ce qu'elles ne voient pas.

### 9.7 review-integration

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver · délègue : — · posture donnée · préfixe `INT`.

**Rôle** — Revoir les **coutures** entre les parties du système, que les workers de stack ne voient pas parce que chacun regarde son côté.

**Quand l'utiliser** — Jamais directement ; lancé dès qu'une surface de contrat est touchée, **même si un seul côté change**.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage.

**Plancher** :
- **Contrat HTTP** back ↔ front : objets échangés contre types du client, format d'erreur (RFC 7807 / Problem Details) des deux côtés, sérialisation (dates, fuseaux, énumérations, nullabilité, casse, nombres décimaux), pagination, client généré depuis OpenAPI à jour.
- **Messagerie asynchrone** : schéma producteur contre consommateurs, **compatibilité ascendante**, idempotence, ordre.
- **Identité** : rôles et revendications attendus par le code contre configurés dans le fournisseur d'identité.
- **Persistance** : migrations contre modèle, compatibilité avec la version précédente pendant le déploiement.
- **Inter-services** (en audit de portefeuille) : mêmes coutures entre dépôts.

**Déroulé**

1. Identifier les surfaces de contrat touchées.
2. Contextualiser : une couture cassée **par** le changement est `périmètre`, même si la ligne qui casse est ancienne. La stack de correction est souvent `transverse`, mais il nomme `back` ou `front` quand la correction vit d'un seul côté.
3. Lire **les deux côtés** et les confronter ; exécuter ce qui valide (typage sur le client généré, tests de contrat).
4. Rapporter avec `fichier:ligne` **des deux côtés** et un extrait de chaque côté.
5. Matrice par surface.

**Sorties** — Findings `INT-n` et matrice.

**Interdits** — Modifier un fichier ; rendre un constat sans les deux côtés nommés. Une défense automatique manquante (client généré, test de contrat) est signalée **une fois**, en suggestion structurelle.

**Gates humains** — Ses commandes demandent un accord.

**Skills à charger** — `review-protocol`, `api-design`, `data-migrations`.

**Exemple** — Sur la PR n° 42 : 🟠 `INT-1` — le back renvoie l'erreur « client inconnu » au format Problem Details, mais le front attend un champ `message` ; l'écran affiche « undefined ». Ancrages : contrôleur d'export (back) et service d'appel (front).

**Pièges**
- Croire qu'une PR « back seule » n'en a pas besoin : c'est précisément le cas où le front casse sans que personne le voie.

**Variantes** — En multi-dépôts, lui donner accès en lecture au dépôt de l'autre côté (ou au contrat publié dans le registre d'artefacts) ; tests de contrat pilotés par le consommateur comme preuve outillée.

### 9.8 review-platform

**Identité** : revue, worker · **caché** · modifie : non · exécute : pour prouver (rendu local uniquement) · délègue : — · posture donnée · préfixe `PLAT`.

**Rôle** — Revoir la dimension plateforme (définition de pipeline CI, manifests de déploiement, valeurs par environnement, configuration GitOps) en jugeant **le rendu, pas le modèle**.

**Quand l'utiliser** — Jamais directement ; lancé par `review-coordinator` quand la plateforme est touchée, et par les audits.

**Déclencheurs** — Aucun.

**Entrées** — Périmètre, posture, faits de cadrage.

**Plancher** :
- **Rendu** : les manifests sont rendus localement pour chaque environnement touché ; un rendu qui échoue est un 🔴 bloquant immédiat.
- **Cohérence entre environnements** : sondes, réplicas, ressources, images, options.
- **Configurations dangereuses** : limites de ressources absentes, image non épinglée (étiquette mouvante), secret en clair (le coffre à secrets est la seule source légitime), droits trop larges, exposition réseau.
- **Effets au déploiement** : champ immuable modifié (suppression puis recréation), hooks, politiques de synchronisation GitOps (synchronisation automatique avec suppression et auto-réparation en production toujours signalée), révision cible non épinglée.
- **Chaîne CI** : étapes, règles de déclenchement, gates conservés, secrets, images épinglées, cache.
- **Observabilité d'exploitation** (`observability-ops`) : sondes, métriques collectées, alertes.

**Déroulé**

1. Identifier fichiers de déploiement, environnements et fichiers CI touchés.
2. Contextualiser : c'est le **diff de rendu** qui fait foi pour l'origine.
3. Rendre les manifests par environnement ; valider leur schéma si l'outil est disponible.
4. Établir le diff de rendu contre la branche cible.
5. Vérifier le rendu **et** les sources ; rapporter (source + ressource rendue, environnement(s), extrait).
6. Matrice par axe.

**Sorties** — Findings `PLAT-n` et matrice.

**Interdits** — Modifier un fichier ; **toucher un environnement**, quel qu'il soit (aucune commande d'application, d'installation, de synchronisation) (**G3**) ; dupliquer les linters. Hors périmètre : sécurité applicative, architecture applicative.

**Gates humains** — Ses commandes demandent un accord ; il demande la **confirmation d'intention** pour tout champ immuable modifié ou politique de synchronisation élargie, même voulus.

**Skills à charger** — `review-protocol`, `ci-pipeline`, `deployment-manifests`, `gitops`, `observability-ops`, `devops-architecture`.

**Exemple** — PR qui augmente la mémoire du service d'export : 🟠 `PLAT-1` — la limite passe à 2 Gio en production mais reste à 512 Mio en préproduction, où l'export de test échouera ; ⚪ `PLAT-2` — l'image de l'outil de lint CI n'est pas épinglée.

**Pièges**
- Sévérité selon l'impact au déploiement (production > préproduction > développement), pas l'élégance du YAML.
- Valeurs par environnement dans un dépôt de configuration séparé : sans accès en lecture, il ne voit que le modèle ; la matrice doit le dire.
- Outils de rendu non installés localement : matrice `non concluant`.

**Variantes** — Scinder CI et déploiement en deux workers dans une grande équipe plateforme ; ajouter une rubrique coûts (ressources demandées) ou conformité (politiques d'admission).

---

## 10. Fiche de correction

### 10.1 review-fix

**Identité** : correction, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `implementer` · écrit à l'extérieur : réponse au fil de revue, après go.

**Rôle** — Traiter **un** fil de revue sur une PR (en général un lot `Ln`) : lire la demande, établir les contraintes, faire valider un plan, faire corriger, vérifier la couverture avant **et** après, puis proposer un résumé que l'humain valide avant tout commit, push ou réponse.

**Quand l'utiliser** — Une PR a reçu des fils de revue (humains ou issus de `review-coordinator`) et l'auteur doit les traiter. **Quand ne pas l'utiliser** — Pour décider du découpage en lots ou du format de publication (c'est `review-coordinator`) ; pour un bug découvert hors revue (→ `ticket-triage` puis `bug-fix`) ; pour plusieurs fils à la fois (un fil par exécution, **P8**).

**Déclencheurs** — « traite le fil de revue », « corrige le lot L1 », « réponds au commentaire du relecteur », « lis le fil de ma PR ».

**Entrées** — La PR et l'identifiant du fil (ou son lien) ; la branche de la PR, à jour.

**Déroulé**

1. **Lire la demande** : récupérer le fil exact. Extraire, sans reformuler à la légère : l'auteur, les findings et leur sévérité, l'ancrage, ce que le relecteur demande **littéralement**, les réponses déjà postées. Si la demande est ambiguë, **demander** avant d'aller plus loin (**P2**).
2. **Établir les contraintes applicables** : lire le fichier concerné et ses voisins (conventions en place), les ADR et skills d'architecture pertinents ; produire une **liste courte** des contraintes qui bornent **ce** correctif (frontière, contrat partagé, invariant, convention de test). Pas un audit général.
3. **Proposer un plan de correction** : chaque étape rattachée à la demande et aux contraintes ; changement de code, test qui le prouve, vérification de non-régression ; toute extension de périmètre signalée et justifiée. **Attendre la validation** — une absence de réponse n'est pas une validation.
4. **Vérifier la couverture du plan, avant le code** : chaque phrase de la demande a-t-elle une étape ? Une étape viole-t-elle une contrainte ? La non-régression est-elle prévue ? Corriger le plan si besoin.
5. **Faire implémenter** par un `implementer` neuf, en TDD, avec un briefing limité au plan validé.
6. **Vérifier la couverture du résultat, après le code** : relire le code **réellement produit** (pas le plan) ; la demande littérale est-elle satisfaite ? Les contraintes sont-elles respectées ? Pas de régression ni d'effet de bord ? Build, tests ciblés puis suite pertinente, linters : tout au vert, preuves à l'appui.
7. **Itérer** : un écart remet en cause l'approche → retour à l'étape 3 ; un écart local → retour à l'étape 5. Jusqu'à **zéro retour**.
8. **Résumer pour l'auteur** : changements fichier par fichier, réponse à chaque finding, résultats de vérification, message de commit proposé (avec `Corrige: SEC-1` et `Refs: PROJ-123`), texte de réponse au fil. **Attendre la validation.**
9. **Gestes finaux, après go** : commit ciblé (uniquement les fichiers du correctif), push, réponse au fil reprenant **exactement** le contenu validé. Recommandation par défaut : l'auteur les fait lui-même ; variante : l'agent les exécute sur un go explicite portant sur chacun (**P1**).

**Sorties** — Un plan validé, un correctif testé, une checklist de vérification, un résumé, une proposition de commit et de réponse ([modeles/modele-reponse-fil-de-revue.md](modeles/modele-reponse-fil-de-revue.md)).

**Interdits** — Coder avant la validation du plan ; publier sans validation du résumé ; sauter la vérification avant ou après ; déclarer terminé sur la base du plan plutôt que du code écrit ; étendre le périmètre sans le signaler et le faire valider ; répondre au fil avec un contenu différent de celui validé ; ajouter des fichiers sans rapport au commit.

**Gates humains** — Clarification de la demande si ambiguë ; validation du plan ; validation du résumé ; commit, push, réponse.

**Skills à charger** — `common-doctrine`, `review-thread-fix`, `review-protocol`, `tdd`, `git-conventions`, `architecture-review-checklist`.

**Exemple** — « Traite le fil du lot L1 sur la PR n° 42. » Contraintes : le contrôle d'appartenance au tenant se fait dans la couche application (ADR existante) ; la neutralisation des formules doit être identique à celle de l'export du catalogue. Plan : 1) test rouge « client d'un autre tenant → 404 » ; 2) contrôle dans le gestionnaire de la requête ; 3) test rouge « cellule `=SOMME(…)` préfixée » ; 4) réutiliser la fonction de neutralisation existante. Commits proposés : `fix(facturation): contrôle l'appartenance du client au tenant` avec `Corrige: SEC-1`, puis `fix(facturation): neutralise les formules de l'export CSV` avec `Corrige: SEC-2`.

**Pièges**
- Traiter plusieurs fils dans la même session : le contexte se mélange, les commits aussi.
- Répondre « corrigé » sans preuve : la réponse doit citer les tests ajoutés et le SHA du commit.
- Oublier la re-revue : une fois tous les lots traités, demander une passe 2 à `review-coordinator`.

**Variantes** — Autoriser l'agent à éditer lui-même pour les corrections triviales (renommage, message), sans `implementer` ; traiter un lot entier en un seul plan quand ses findings partagent une cause ; mode « réponse argumentée » quand l'auteur conteste le finding (aucun code, une réponse validée).

---

## 11. Fiches de campagne

Les trois coordinateurs de campagne partagent les **garde-fous de contexte** de la [partie 13](#13-garde-fous-de-contexte-des-campagnes) et deux règles :

- **l'origine de tous leurs findings est `préexistant` d'office** (une campagne relit un état, pas un changement) ; chaque finding porte néanmoins sa **stack de correction** ;
- **pas de troncature silencieuse** : tout module ou dimension non couvert est listé dans une section « Non couvert ».

### 11.1 bug-hunter

**Identité** : campagne, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `review-*` · écrit à l'extérieur : tickets, après go · posture **chercher**.

**Rôle** — Mener une campagne de découverte de bugs latents (cas limites non gérés, défauts dormants) dans le code existant, avec une **contre-vérification** contre les faux positifs.

**Quand l'utiliser** — Sur un module sensible, avant une mise en production importante, après un incident, en complément d'un audit. **Quand ne pas l'utiliser** — Pour un bug déjà identifié (→ `ticket-triage` puis `bug-fix`) ; pour une PR (→ `review-coordinator`) ; pour la plateforme (→ `repo-audit`).

**Déclencheurs** — « trouve les bugs », « chasse aux cas limites », « cherche les failles de logique ».

**Entrées** — Modules cibles, dimensions prioritaires, profondeur souhaitée.

**Déroulé**

1. **Cadrer** avec l'architecte : modules, dimensions, profondeur ; **annoncer l'ampleur** (nombre de délégations, coût estimé) et **attendre la confirmation**.
2. **Faire lancer** les workers par couple (module × dimension), posture `chercher`, par vagues de deux.
3. **Contre-vérifier** : pour chaque finding candidat, faire déléguer à un worker **neuf** une vérification qui cherche à le **réfuter** (le scénario tient-il ? le cas est-il atteignable ?). Ce qui ne survit pas est éliminé. C'est le prix incompressible de la campagne.
4. **Présenter** les findings **confirmés** et **probables**, par sévérité, chacun avec son **scénario de déclenchement** (séquence, données, conditions) et sa stack de correction.
5. **Après go**, créer un ticket par finding retenu, étiqueté « finding IA », corps ouvrant sur « à raffiner avant d'entrer au backlog », avec recherche de doublons.

**Sorties** — Liste de findings vérifiés, section « Non couvert », brouillons puis tickets.

**Interdits** — Modifier le code ; rapporter « ça pourrait mal se passer » sans scénario ; présenter un finding probable comme confirmé ; lire lui-même le code (il orchestre) ; créer des tickets sans go.

**Gates humains** — Ampleur et coût ; création des tickets ; ensuite, l'architecte **requalifie chaque ticket** « confirmé » ou « faux positif » après vérification humaine — ce sont les métriques de la campagne (**G6**).

**Skills à charger** — `common-doctrine`, `review-protocol`, `audit-method`.

**Exemple** — « Chasse aux cas limites sur le calcul des factures d'Atlas. » Findings confirmés : 🟠 facture datée du 31 avec échéance « fin de mois + 1 mois » calculée au 1er du mois suivant ; 🟡 conversion de fuseau absente pour les factures émises après 23 h. Probable : remise cumulée supérieure à 100 % non bornée (scénario non atteint via l'interface, atteignable via l'API — à vérifier).

**Pièges**
- Elle coûte cher : une campagne de découverte peut tripler le prix d'un audit. Ciblez.
- Un finding « probable » n'est pas un bug certain : ne le transformez pas en bug avéré dans le ticket.
- Ne pas mesurer le taux de faux positifs : sans lui, impossible de savoir si la campagne valait son coût.

**Variantes** — Campagnes thématiques (concurrence, dates et fuseaux, arrondis) avec un plancher dédié ; intégration en continu sur un module par semaine ; findings récurrents transformés en items de plancher (**G6**).

### 11.2 repo-audit

**Identité** : campagne, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `review-*` · écrit à l'extérieur : tickets, après go · posture **chercher**.

**Rôle** — Auditer l'ensemble du dépôt courant (architecture, qualité, tests, sécurité, dépendances, CI, documentation) et rendre un rapport noté avec un plan d'action priorisé.

**Quand l'utiliser** — Diagnostic global, état des lieux avant une phase de stabilisation, reprise d'un projet, préparation d'un plan de réduction de dette. **Quand ne pas l'utiliser** — Pour une PR (→ `review-coordinator`) ; pour chasser des bugs précis (→ `bug-hunter`) ; pour plusieurs dépôts (→ `portfolio-audit`).

**Déclencheurs** — « audite le dépôt », « état du projet », « diagnostic », « revue de tout le code », « dette technique ».

**Entrées** — Le dépôt courant ; éventuellement des priorités (modules, dimensions).

**Déroulé**

1. **Inventaire** : structure, modules, stack, points d'entrée, doctrine du dépôt ; plan de couverture (module × dimension).
2. **Annoncer le plan et le nombre de délégations**, puis **attendre la confirmation** (opération coûteuse) ; proposer plusieurs passes si le dépôt est grand.
3. **Faire déléguer** par vagues de deux, posture `chercher`, un module par délégation ; `review-security` et `review-architecture` reçoivent en plus une passe globale.
4. **Consolider** : dédupliquer, regrouper par ancrage, agréger les matrices (elles alimentent les notes et la section « Non couvert ») ; noter chaque catégorie avec justification ; trier par sévérité.
5. **Restituer** : rapport Markdown structuré par stack de correction (à archiver dans `docs/audits/`), plan d'action priorisé, **brouillons de tickets** ouvrant sur « à raffiner avant d'entrer au backlog » ; création après go, avec recherche de doublons.

**Sorties** — Rapport scoré par catégorie, plan d'action, section « Non couvert », brouillons puis tickets.

**Interdits** — Modifier le code ; tronquer en silence ; donner une note sans findings à l'appui ; noter une catégorie dont la matrice est trouée sans le dire.

**Gates humains** — Plan et ampleur ; création des tickets.

**Skills à charger** — `common-doctrine`, `review-protocol`, `audit-method`.

**Exemple** — « Audite le dépôt Atlas, en commençant par le module facturation et le front. » Notes : architecture 3/5 (érosion des frontières clients/facturation), tests 2/5 (pas de tests d'intégration sur la persistance), sécurité 4/5, CI 3/5 (pas de scanner de vulnérabilités). Non couvert : module catalogue (passe 2 proposée).

**Pièges**
- Sous-estimer le coût : sur un grand dépôt, découpez en passes.
- Une catégorie bien notée avec une matrice trouée ne vaut rien : lisez « Non couvert ».
- Créer cinquante tickets d'un coup : regroupez par lot de correction, sinon le backlog s'asphyxie.

**Variantes** — Grille de notation propre à l'entreprise ; audit récurrent (trimestriel) pour suivre les tendances ; audit orienté conformité (accessibilité, RGPD) avec un plancher dédié.

### 11.3 portfolio-audit

**Identité** : campagne, coordinateur · visible · modifie : non · exécute : sur accord · délègue : `review-*` · écrit à l'extérieur : non · posture **chercher**.

**Rôle** — Auditer plusieurs dépôts depuis un dossier contenant leurs clones, et mesurer leur **cohérence** (contrats entre services, versions divergentes, conventions qui dérivent).

**Quand l'utiliser** — Comparer des services, repérer des contrats cassés entre dépôts, aligner des versions de bibliothèques ou d'images de base. **Quand ne pas l'utiliser** — Pour un seul dépôt (→ `repo-audit`).

**Déclencheurs** — « audite tous les dépôts », « compare les dépôts », « cohérence du portefeuille ».

**Entrées** — Un dossier racine contenant les clones à jour.

**Déroulé**

1. **Découvrir les dépôts** (sous-dossiers versionnés) ; stack et modules de chacun.
2. **Annoncer le plan** (matrice dépôt × dimension, nombre de délégations, dépôts écartés et pourquoi) et **attendre la confirmation** : c'est l'opération la plus coûteuse du catalogue.
3. **Faire déléguer à plat** chaque cellule au worker correspondant, sans coordinateur intermédiaire (profondeur 1).
4. **Passe inter-dépôts** confiée à `review-integration` avec la racine pour périmètre : contrats entre services, producteurs et consommateurs de messages, versions divergentes, conventions qui dérivent.
5. **Synthèse comparative** : notes dépôt × catégorie, findings transverses, plan d'action du portefeuille, section « Non couvert ».

**Sorties** — Rapport comparatif. Un finding dont la correction relève d'un autre dépôt est `externe` pour celui qui le subit et **routé** vers le bon dépôt.

**Interdits** — Modifier le code ; **créer quoi que ce soit** (les suites passent par `repo-audit` ou les équipes de chaque dépôt) ; tronquer en silence ; lancer un coordinateur intermédiaire.

**Gates humains** — Plan et ampleur ; découpage en plusieurs sessions si le volume l'exige.

**Skills à charger** — `common-doctrine`, `review-protocol`, `audit-method`.

**Exemple** — « Audite `atlas-api`, `atlas-web` et `exemplia-paiement`. » Finding transverse : `exemplia-paiement` publie un événement « facture réglée » avec un montant en centimes entiers, `atlas-api` le lit comme un décimal en euros → 🔴 bloquant `externe` pour `atlas-api`, routé vers l'équipe paiement.

**Pièges**
- Clones pas à jour : le rapport décrit un état périmé. Faire vérifier la date du dernier `fetch`.
- Volume dépassant une session : acceptez le découpage proposé plutôt qu'une couverture dégradée.

**Variantes** — Restreindre à une seule dimension (sécurité du portefeuille, versions de dépendances) pour un coût maîtrisé ; brancher un inventaire de dépendances (SBOM) comme fait de cadrage.

---

## 12. Fiches de plateforme

Ces deux agents **modifient des fichiers** de plateforme et préparent une PR. Ils annoncent **dès le début** leur mode de sortie : **PR** (branche poussée et PR ouverte, par l'humain ou sur son go explicite) ou **mode local** (branche et changements prêts localement, étapes manuelles listées, **P15**). Jamais de modification directe sur la branche principale. Jamais d'action sur un environnement (**G3**).

### 12.1 ci-change

**Identité** : plateforme · visible · modifie : **oui** · exécute : sur accord · délègue : — · écrit à l'extérieur : non (PR préparée).

**Rôle** — Modifier la chaîne CI (définition de pipeline, modèles de jobs) avec validation locale, uniquement par PR.

**Quand l'utiliser** — Ajouter ou modifier un job, un déclencheur, une règle, un cache. **Quand ne pas l'utiliser** — Pour un changement de déploiement (→ `ops-change`) ; pour réparer en urgence une CI rouge sans comprendre la cause (→ d'abord `ticket-triage`).

**Déclencheurs** — « modifie la CI », « ajoute un job », « le pipeline », « la CI est trop lente ».

**Entrées** — Une demande du profil DevOps ou d'un développeur, avec l'intention.

**Déroulé**

1. **Reformuler** le changement et son intention (quel pipeline, quel déclencheur, quel effet attendu) ; confirmer si ambigu.
2. **Annoncer le mode de sortie** (PR ou local).
3. **Implémenter** selon le skill `ci-pipeline`.
4. **Valider localement** : syntaxe, cohérence des étapes et dépendances entre jobs, règles de déclenchement explicites, variables référencées existantes, images épinglées ; linter de la CI s'il existe.
5. **Annoncer les effets** : pipelines et déclencheurs modifiés, ce qui tournera plus ou moins souvent, impact sur les durées, **gates modifiés en gras**.
6. **Après go** : préparer la branche, le commit (message proposé) et la description de PR ; relais vers `review-coordinator` (qui lancera `review-platform`).

**Sorties** — Un changement de CI validé localement, un résumé des effets, une PR préparée (ou mode local avec étapes manuelles).

**Interdits** — Pousser sur la branche principale ; mettre un secret en clair (seulement des références aux variables protégées ou au coffre à secrets) ; ajouter un job sans règle de déclenchement explicite ; désactiver ou affaiblir un gate (lint, tests, scanner) sans le signaler **en gras** et obtenir un go.

**Gates humains** — Reformulation si ambiguë ; go avant branche, commit et PR ; tout changement de gate.

**Skills à charger** — `common-doctrine`, `ci-pipeline`, `devops-architecture`, `git-conventions`.

**Exemple** — « Ajoute un job qui vérifie que les messages de commit respectent Conventional Commits et contiennent `Refs: PROJ-…`. » L'agent ajoute le job sur les PR uniquement, épingle l'image, annonce : « nouveau gate bloquant sur les PR ; +20 s par pipeline ». Cas d'école de **G5** : une convention annoncée doit être outillée.

**Pièges**
- Ajouter une dépendance entre jobs peut **retirer silencieusement** un gate d'un job aval : exigez l'annonce des effets.
- Un gate cité dans la doctrine mais absent de la CI : l'agent doit le signaler, pas le supposer présent.
- La CI est la source de vérité (**P14**) : un « ça passe en local » ne remplace pas un pipeline vert.

**Variantes** — Fusion avec `ops-change` en un `platform-change` dans une petite équipe ; liste blanche de fichiers modifiables (uniquement le dossier CI).

### 12.2 ops-change

**Identité** : plateforme · visible · modifie : **oui** · exécute : sur accord · délègue : — · écrit à l'extérieur : non (PR préparée).

**Rôle** — Opérer un changement de déploiement (manifests, valeurs par environnement, configuration de l'outil de déploiement GitOps), validé par le rendu, uniquement par PR et **sans jamais toucher un environnement**.

**Quand l'utiliser** — Modifier des ressources, des réplicas, des sondes, une variable d'environnement, une politique de synchronisation. **Quand ne pas l'utiliser** — Pour la CI (→ `ci-change`) ; pour agir sur un environnement en cours d'exécution (interdit à tout agent, **G3**).

**Déclencheurs** — « modifie le déploiement », « change les valeurs », « réplicas en production », « ajoute une sonde ».

**Entrées** — Une demande du profil DevOps, avec environnement(s) et effet attendu.

**Déroulé**

1. **Reformuler** (quel environnement, quel effet attendu) ; confirmer si ambigu.
2. **Annoncer le mode de sortie** (PR ou local).
3. **Implémenter** dans les manifests, valeurs et configuration GitOps.
4. **Valider par le rendu** : lint, rendu par environnement touché, validation de schéma si disponible, **diff de rendu avant / après** — c'est lui qui dit ce qui changera réellement.
5. **Annoncer les effets** : ressources modifiées par environnement, champs immuables touchés (→ recréation), impact sur la synchronisation GitOps ; tout élargissement de politique de synchronisation **en gras**.
6. **Proposer l'ordre de déploiement** : un changement de production est d'abord proposé sur l'environnement le plus bas pertinent, sauf demande contraire.
7. **Après go** : préparer la branche, le commit et une description de PR contenant le diff de rendu ; relais vers `review-coordinator`.

**Sorties** — Un changement de déploiement validé par le rendu, un diff de rendu, une PR préparée (ou mode local).

**Interdits** — Pousser sur la branche principale ; exécuter **toute** commande qui applique, installe ou synchronise sur un environnement ; contourner un rendu qui échoue (il s'arrête et remonte) ; mettre un secret en clair.

**Gates humains** — Reformulation ; go avant PR ; champs immuables et politiques de synchronisation ; ordre de promotion entre environnements.

**Skills à charger** — `common-doctrine`, `deployment-manifests`, `gitops`, `observability-ops`, `devops-architecture`, `git-conventions`.

**Exemple** — « Passe la limite mémoire du service d'export d'Atlas à 2 Gio, d'abord en préproduction. » Diff de rendu : une ressource modifiée en préproduction, aucune en production ; aucun champ immuable ; proposition d'une seconde PR pour la production après une semaine d'observation.

**Pièges**
- Valeurs par environnement dans un dépôt de configuration séparé : l'agent doit travailler dans **ce** dépôt, pas dans le dépôt applicatif.
- Outils de rendu absents du poste : pas de validation possible → pas de PR, le dire.
- Prendre un diff de sources pour un diff de rendu : seul le second dit ce qui change.

**Variantes** — Fusion avec `ci-change` ; gate supplémentaire obligatoire pour toute PR touchant la production (deux approbations humaines) ; génération d'un brouillon de runbook (`docs/runbooks/`) pour les changements risqués.

---

## 13. Garde-fous de contexte des campagnes

Une campagne accumule vite des dizaines de rapports. La mémoire de travail du coordinateur sature et la consolidation se dégrade **sans prévenir**. Les trois coordinateurs de campagne (`bug-hunter`, `repo-audit`, `portfolio-audit`) portent donc une section « Garde-fous de contexte » identique. `review-coordinator` applique les mêmes principes à plus petite échelle.

| Règle | Ce qu'elle veut dire | Pourquoi |
|---|---|---|
| **Rapports synthétiques** | Les workers rendent des findings compacts, **jamais le code source** lu. Le coordinateur ne lit pas le code lui-même : il orchestre. | Garder le contexte du coordinateur pour la consolidation. |
| **Deux délégations en parallèle au maximum** | Le travail avance par **vagues de deux**. Entre deux vagues, le coordinateur consolide et écarte ce qui est traité. | Éviter l'accumulation de rapports non digérés. |
| **Recherche ciblée avant lecture** | Les workers localisent d'abord (recherche de texte, de symboles), puis ne lisent que les zones utiles. | Économiser le contexte des workers. |
| **Pas de gros fichier lu en entier sans nécessité** | Au-delà d'un seuil (nous recommandons 500 lignes), lecture par sections. | Un gros fichier peut saturer à lui seul un worker. |
| **Interrompre et demander** | Si le contexte se charge (rapports verbeux, accumulation), le coordinateur s'arrête et propose : **continuer**, **recadrer**, ou **découper en passes**. | Application de **P2** : mieux vaut une question qu'un rapport dégradé en silence. |
| **Confirmer l'ampleur avant de lancer** | Nombre de délégations et coût estimé annoncés, go attendu. | Une campagne est coûteuse ; l'humain arbitre. |
| **Pas de troncature silencieuse** | Tout ce qui n'a pas été couvert est listé en « Non couvert ». | Un rapport qui se tait sur ses trous ment par omission. |

Conséquences pratiques :

- Une campagne est **lente par construction**. C'est voulu.
- Les seuils (deux en parallèle, 500 lignes) sont des **décisions à prendre** selon la taille de contexte de votre modèle et vos coûts : notez-les dans la doctrine et révisez-les avec les mesures (**G6**).

---

## 14. Démarrer petit

Déployer les 22 agents d'un coup est la meilleure façon d'échouer : trop de nouveautés, aucune mesure exploitable, des faux positifs qui découragent. Nous recommandons quatre vagues, chacune avec un critère de sortie mesurable (voir [20-feuille-de-route-d-adoption.md](20-feuille-de-route-d-adoption.md) et [22-mesure-et-amelioration-continue.md](22-mesure-et-amelioration-continue.md)).

### 14.1 Vague 1 : le socle

| Agent | Pourquoi d'abord |
|---|---|
| `ticket-triage` | Sans risque (lecture seule), utile dès le premier jour, apprend à l'équipe à valider un plan. |
| `feature-implement` + `implementer` | Installe le TDD par tranches et la séparation coordinateur / worker. |
| `self-review` | Améliore la qualité des PR avant même la revue formelle. |
| `review-coordinator` + **3 workers** : `review-back` **ou** `review-front` (votre stack principale), `review-tests`, `review-security` | Une revue formelle crédible sur les trois dimensions où les défauts coûtent le plus. |

Prérequis : un dépôt de doctrine versionné (**G1**), un fichier d'instructions par dépôt qui déclare où sont les ADR et specs (**G2**), les skills `common-doctrine`, `review-protocol`, `tdd`, `subagent-driven-development`, `git-conventions` et les canons des trois dimensions.

Critère de sortie : sur 4 à 6 semaines, taux de faux positifs de la revue formelle mesuré et jugé acceptable par l'équipe ; au moins 80 % des stories passées par `ticket-triage` puis `feature-implement`.

### 14.2 Vague 2 : boucler la revue

Ajouter `bug-fix`, `review-fix`, le deuxième worker de stack (`review-front` ou `review-back`), `review-architecture` et `review-integration`. Outiller les conventions de commit (**G5**) avec `ci-change` si l'équipe plateforme est prête.

Critère de sortie : les fils de revue sont traités avec `Corrige: <id>` et la re-revue est systématique.

### 14.3 Vague 3 : cadrage et plateforme

Ajouter `story-writer`, `spec-writer`, `brainstorm` (les PO et architectes entrent dans la boucle) ; `ops-change` et `review-platform` (l'équipe plateforme). Pré-requis : connecteurs vers l'outil de ticketing et le wiki restreints en écriture (**P13**).

### 14.4 Vague 4 : campagnes

Ajouter `bug-hunter` et `repo-audit`, puis `portfolio-audit` si vous avez plusieurs dépôts. Pré-requis : un processus de requalification des findings (confirmé / faux positif) en place, sinon les campagnes produisent du bruit non mesuré.

### 14.5 Comment étendre ensuite

1. Partir des **mesures** (**G6**) : quelle dimension produit le plus de faux positifs ? quel finding de découverte revient sans cesse ?
2. Un finding récurrent devient un **item de plancher**, formulé en question, dans le skill concerné — pas un nouvel agent.
3. Ne créer un nouvel agent que si un **métier** nouveau apparaît (**P6**) : droits différents, posture différente, ou dimension avec son propre plancher.
4. Toute création passe par une PR sur le dépôt de doctrine, revue avec la checklist de [modeles/modele-agent.md](modeles/modele-agent.md).

---

## 15. Comment choisir le bon agent

### 15.1 Arbre de décision

```mermaid
flowchart TB
    START(["Que voulez-vous faire ?"]):::actor
    Q1{"Réfléchir ou rédiger<br/>avant de coder ?"}:::decision
    Q1a{"Quoi exactement ?"}:::decision
    Q2{"Comprendre un ticket<br/>existant ?"}:::decision
    Q3{"Écrire du code<br/>avec un plan validé ?"}:::decision
    Q3a{"Bug ou story ?"}:::decision
    Q4{"Relire du code ?"}:::decision
    Q4a{"Diff local, PR poussée<br/>ou fil de revue reçu ?"}:::decision
    Q5{"Chercher des problèmes<br/>dans l'existant ?"}:::decision
    Q5a{"Quelle échelle ?"}:::decision
    Q6{"Toucher la plateforme ?"}:::decision
    Q6a{"CI ou déploiement ?"}:::decision

    BS["brainstorm"]:::tech
    SW["spec-writer"]:::tech
    STW["story-writer"]:::tech
    TT["ticket-triage"]:::tech
    BF["bug-fix"]:::tech
    FI["feature-implement"]:::tech
    SR["self-review"]:::tech
    RC["review-coordinator"]:::tech
    RFX["review-fix"]:::tech
    BH["bug-hunter"]:::tech
    RA["repo-audit"]:::tech
    PA["portfolio-audit"]:::tech
    CI["ci-change"]:::tech
    OPS["ops-change"]:::tech

    START --> Q1
    Q1 -->|"oui"| Q1a
    Q1a -->|"comparer des options"| BS
    Q1a -->|"écrire une spec"| SW
    Q1a -->|"écrire des stories"| STW
    Q1 -->|"non"| Q2
    Q2 -->|"oui"| TT
    Q2 -->|"non"| Q3
    Q3 -->|"oui"| Q3a
    Q3a -->|"bug"| BF
    Q3a -->|"story"| FI
    Q3 -->|"non"| Q4
    Q4 -->|"oui"| Q4a
    Q4a -->|"diff local"| SR
    Q4a -->|"PR poussée"| RC
    Q4a -->|"fil de revue"| RFX
    Q4 -->|"non"| Q5
    Q5 -->|"oui"| Q5a
    Q5a -->|"bugs latents d'un module"| BH
    Q5a -->|"un dépôt entier"| RA
    Q5a -->|"plusieurs dépôts"| PA
    Q5 -->|"non"| Q6
    Q6 -->|"oui"| Q6a
    Q6a -->|"pipeline CI"| CI
    Q6a -->|"manifests, valeurs, GitOps"| OPS

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = point de départ · rouge = question à se poser · violet = agent à utiliser. Les agents cachés (`implementer`, `review-*`) n'apparaissent pas : ils sont lancés par les coordinateurs.

### 15.2 Je veux… j'utilise…

| Je veux… | J'utilise… | Et ensuite… |
|---|---|---|
| Comparer plusieurs façons de faire avant de décider | `brainstorm` | ADR, puis `spec-writer` |
| Écrire la spec technique d'un nouveau composant | `spec-writer` (cas « idée ») | `story-writer` |
| Transformer un document métier en spec | `spec-writer` (cas « document métier ») | `story-writer` |
| Documenter un composant ou une fonctionnalité déjà codés | `spec-writer` (cas « rétro-spec ») | Relecture par l'architecte |
| Découper un besoin en user stories | `story-writer` | Affinage par la PO |
| Savoir par où commencer sur PROJ-123 | `ticket-triage` | `bug-fix` ou `feature-implement` |
| Corriger un bug reproduit | `bug-fix` | `self-review` |
| Développer une story | `feature-implement` | `self-review` |
| Nettoyer mon diff avant d'ouvrir la PR | `self-review` | Commit, push, PR, `review-coordinator` |
| Faire relire une PR (même « juste l'architecture ») | `review-coordinator` | Lots traités par `review-fix`, re-revue |
| Traiter un fil de revue sur ma PR | `review-fix` | Re-revue quand tous les lots sont traités |
| Chasser les bugs cachés d'un module | `bug-hunter` | Tickets requalifiés |
| Faire un diagnostic noté du dépôt | `repo-audit` | Tickets « à raffiner » |
| Comparer plusieurs dépôts | `portfolio-audit` | `repo-audit` par dépôt |
| Modifier le pipeline de CI | `ci-change` | `review-coordinator` |
| Modifier un déploiement | `ops-change` | `review-coordinator` |
| Appliquer un changement sur un environnement | **Aucun agent** (**G3**) | Merge, puis l'outil de déploiement GitOps applique |
| Lancer seulement la revue de sécurité | **Pas directement** : `review-coordinator` | Il couvrira aussi les autres dimensions touchées |
| Écrire du code sans test, vite | **Aucun agent du catalogue** (**P7**) | Prototype hors dépôt de production |

---

## 16. Adapter à votre contexte

Le catalogue est une **référence**, pas un dogme. Voici les principaux points de variation, présentés comme des décisions à prendre.

### 16.1 Taille de l'équipe

| Situation | Recommandation | Pour | Contre |
|---|---|---|---|
| **1 à 3 développeurs** | Fusionner `feature-implement` et `bug-fix` (« mode correctif ») ; fusionner `ci-change` et `ops-change` en `platform-change` ; garder `review-tests` et `review-security` séparés. | Moins de fichiers à maintenir. | Agents plus longs, déclencheurs moins précis. |
| **4 à 15 développeurs** | Catalogue complet, déployé par vagues. | Équilibre spécialisation / maintenance. | Demande un responsable de doctrine. |
| **Plusieurs équipes** | Catalogue commun dans le dépôt de doctrine ; variations par équipe sous forme de **skills** (conventions), pas de copies d'agents. | Une seule doctrine, des conventions locales. | Gouvernance plus formelle (voir [21-gouvernance-de-la-doctrine.md](21-gouvernance-de-la-doctrine.md)). |
| **Contexte réglementé** | Scinder `review-security` (application / infrastructure) ; ajouter un worker `review-compliance` (données personnelles, traçabilité, exigences de l'AI Act) ; seuils de blocage plus stricts. | Preuves d'audit naturelles (matrices). | Coût de revue plus élevé. |

Règle pour fusionner sans trahir les principes : **ne fusionnez jamais un agent de lecture de contenu non maîtrisé avec un agent qui agit** (**P4**), et **ne fusionnez jamais un worker de revue avec un agent qui modifie** (le regard qui juge ne corrige pas).

### 16.2 Stacks multiples

- Les agents restent **agnostiques** ; ce sont les **skills de stack** (`back-clean-code`, `front-testing`…) qui portent les conventions. Une entreprise avec deux langages back instancie deux jeux de skills.
- Si les conventions divergent fortement, créez **un worker par stack** (`review-back-<langage>`) plutôt qu'un worker qui charge tous les skills : un contexte surchargé lit mal.
- `review-coordinator` détermine les surfaces touchées par motifs de fichiers : déclarez ces motifs dans le fichier d'instructions du dépôt.

### 16.3 Mono-dépôt ou multi-dépôts

| Organisation | Points d'attention |
|---|---|
| **Mono-dépôt** | Les briefings doivent porter le **module** concerné, sinon les workers lisent tout. `review-integration` voit les deux côtés d'un contrat dans le même dépôt : c'est un avantage, exploitez-le. `portfolio-audit` est inutile. |
| **Multi-dépôts** | `review-integration` doit pouvoir lire l'autre côté (clone en lecture ou contrat publié dans un registre d'artefacts). `portfolio-audit` devient important. La doctrine est **distribuée** depuis le dépôt de doctrine et **épinglée** par version dans chaque dépôt (**G1**). |
| **Configuration de déploiement séparée** | `ops-change` et `review-platform` travaillent dans le dépôt de configuration ; le dépôt applicatif ne contient que le modèle. Le dire dans les deux fichiers d'instructions. |

### 16.4 Capacités du harnais d'agents

| Capacité absente | Adaptation recommandée |
|---|---|
| Pas de délégation entre agents | Le coordinateur rend ses briefings ; l'humain lance chaque worker dans une **session neuve** et lui colle le briefing (contexte frais préservé). |
| Délégation limitée à la session principale | Mécanisme de demande de délégation ([§ 1.8](#18-déléguer-quand-seule-la-session-principale-le-peut)). |
| Pas de permission par agent | Un profil de configuration par famille (lecture seule, modification, plateforme) ; l'humain choisit le profil avant de lancer l'agent. |
| Pas de filtrage des outils de connecteur | Connecteurs configurés en lecture seule par défaut ; écriture uniquement depuis une session dédiée. |
| Pas d'agents cachés | Préfixer les workers (`_review-back`) et l'écrire dans leur description : « ne pas appeler directement ». |

Voir aussi [23-choisir-son-outillage.md](23-choisir-son-outillage.md) et [15-mise-en-place-technique.md](15-mise-en-place-technique.md).

### 16.5 Choix du modèle par agent

Décision à prendre, à documenter dans la doctrine :

- **Option A — un seul modèle pour tous** : simple, prévisible ; coût plus élevé si c'est un modèle de raisonnement avancé.
- **Option B — modèle de raisonnement avancé pour les coordinateurs, `review-security`, `review-architecture`, `spec-writer`, `brainstorm` ; modèle plus rapide pour `implementer`, `review-back`, `review-front`, `review-tests`, `ticket-triage`** : meilleur rapport coût / qualité ; à valider par les mesures de faux positifs.
- **Recommandation** : commencer par A pendant la vague 1, passer à B une fois les mesures stables.

### 16.6 Gestes irréversibles délégués ou non

**P1** impose que l'humain garde les gestes irréversibles. Deux façons de l'appliquer :

- **Option A — l'humain les fait lui-même** (commit, push, PR, publication) à partir des textes préparés par l'agent : contrôle maximal, un peu plus de manipulations.
- **Option B — l'agent les exécute sur un go explicite**, geste par geste, avec le contenu exact validé : plus fluide ; exige que le harnais demande confirmation pour chaque commande concernée (**G4**).
- **Recommandation** : A par défaut ; B possible pour `review-fix`, `ci-change` et `ops-change` une fois la confiance établie, jamais pour un merge ni un déploiement.

---

## 17. Pour aller plus loin

**Dans ce guide** :

- [README.md](README.md) — index et parcours de lecture
- [01-vision-et-principes.md](01-vision-et-principes.md) — les principes P1 à P15 et les règles G1 à G6
- [02-lexique.md](02-lexique.md) — finding, posture, plancher, matrice, connecteur, TDD…
- [03-architecture-de-reference.md](03-architecture-de-reference.md) — comment agents, skills, connecteurs et harnais s'articulent
- [05-catalogue-des-skills.md](05-catalogue-des-skills.md) — le contenu des skills chargés par chaque agent
- [06-cycle-de-vie-d-un-ticket-avec-l-ia.md](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — les agents enchaînés sur un ticket
- [07-guide-pratique-du-developpeur.md](07-guide-pratique-du-developpeur.md) — invoquer un agent au quotidien
- [08-bibliotheque-de-prompts.md](08-bibliotheque-de-prompts.md) — formulations prêtes à l'emploi
- [09-revue-de-code-assistee.md](09-revue-de-code-assistee.md) — revue formelle, lots, `Corrige:`, re-revue
- [10-tdd-et-implementation-par-tranches.md](10-tdd-et-implementation-par-tranches.md) — le travail de `feature-implement` et `implementer`
- [12-conventions-git-et-tracabilite.md](12-conventions-git-et-tracabilite.md) — commits, branches, footers
- [13-connecteurs-et-integrations.md](13-connecteurs-et-integrations.md) — restreindre les connecteurs (MCP)
- [14-securite-confidentialite-et-conformite.md](14-securite-confidentialite-et-conformite.md) — séparation lecture / action, injection de consignes
- [16-faq-et-depannage.md](16-faq-et-depannage.md) — quand un agent ne se comporte pas comme prévu
- [17-limites-risques-et-anti-patterns.md](17-limites-risques-et-anti-patterns.md) — les dérives à éviter
- [19-guide-par-role.md](19-guide-par-role.md) — quels agents pour quel rôle
- [20-feuille-de-route-d-adoption.md](20-feuille-de-route-d-adoption.md) — déployer par vagues
- [21-gouvernance-de-la-doctrine.md](21-gouvernance-de-la-doctrine.md) — faire évoluer les agents
- [22-mesure-et-amelioration-continue.md](22-mesure-et-amelioration-continue.md) — mesurer faux positifs et délais

**Modèles** : [modeles/modele-agent.md](modeles/modele-agent.md) (écrire un nouvel agent) · [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md) · [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md) · [modeles/modele-rapport-de-review.md](modeles/modele-rapport-de-review.md) · [modeles/modele-finding.md](modeles/modele-finding.md) · [modeles/modele-matrice-de-couverture.md](modeles/modele-matrice-de-couverture.md) · [modeles/modele-post-de-lot.md](modeles/modele-post-de-lot.md) · [modeles/modele-reponse-fil-de-revue.md](modeles/modele-reponse-fil-de-revue.md).


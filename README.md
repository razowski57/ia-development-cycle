# Mettre en place l'IA dans le développement logiciel — guide de référence

> **Ce dossier est un point de départ réutilisable** pour toute entreprise qui veut introduire des assistants d'IA (agents) dans son cycle de développement logiciel de façon **maîtrisée, traçable et sûre**.
>
> Il décrit une **pratique cible recommandée** : principes, architecture du dispositif, catalogue d'agents et de compétences (skills), process de bout en bout, revue de code assistée, sécurité et conformité, feuille de route d'adoption, gouvernance, mesure, modèles prêts à copier.
>
> Il est **indépendant** de toute plateforme (forge, outil de ticketing, CI, harnais d'agents, fournisseur de modèle) et de toute stack technique. Les exemples s'appuient sur une entreprise et un produit **fictifs** : *Exemplia* et son application *Atlas* (modules clients, catalogue, facturation ; tickets `PROJ-123`).
>
> Chaque document commence par « à qui il s'adresse », se termine par une section **« Adapter à votre contexte »**, et un [lexique](02-lexique.md) explique chaque terme.

---

## L'essentiel en 30 secondes

- Une **équipe d'agents spécialisés** (préparer un ticket, implémenter en TDD, relire, auditer, documenter…) s'appuie sur des **skills** : méthodes, checklists et conventions écrites une fois, partagées par ceux qui écrivent et ceux qui relisent.
- Les agents **préparent, proposent et vérifient** ; les **humains décident et signent** : plan, commit, push, PR, publication, merge, déploiement.
- **En cas de doute, l'agent demande**, avec options et recommandation.
- **Test d'abord**, toujours ; **un sujet par PR** ; **relecture par des agents neufs**, une dimension chacun, avec une **matrice de ce qui a été vérifié — et de ce qui ne l'a pas été**.
- Tout ce qu'un agent publie est un **brouillon étiqueté**, validé par un humain.
- La **doctrine** (agents, skills, instructions) est **versionnée, revue et distribuée** comme du code ; chaque dépôt déclare où trouver ses décisions et ses specs.
- La **CI** reste la source de vérité ; aucun agent ne touche un environnement d'exécution.

---

## Par où commencer ?

> **Pour démarrer tout de suite** : le [kit vague 1](kit-vague-1/README.md) contient une charte courte, un fichier d'instructions type pour un dépôt .NET, 4 agents et 2 skills prêts à copier.

| Vous êtes… | Lisez d'abord | Puis |
|---|---|---|
| **Direction / sponsor** | [01 — Vision et principes](01-vision-et-principes.md) | [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md), [22 — Mesure](22-mesure-et-amelioration-continue.md) |
| **Responsable de la mise en place** | [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md) | [03 — Architecture de référence](03-architecture-de-reference.md), [21 — Gouvernance](21-gouvernance-de-la-doctrine.md), [15 — Mise en place technique](15-mise-en-place-technique.md), [23 — Choisir son outillage](23-choisir-son-outillage.md), [24 — Méthodologies de référence](24-methodologies-de-reference.md) |
| **Architecte** | [09 — Revue de code assistée](09-revue-de-code-assistee.md) | [04 — Agents](04-catalogue-des-agents.md), [05 — Skills](05-catalogue-des-skills.md), [17 — Limites et anti-patterns](17-limites-risques-et-anti-patterns.md) |
| **Développeur** | [06 — Cycle de vie d'un ticket](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) | [07 — Guide pratique](07-guide-pratique-du-developpeur.md), [08 — Prompts](08-bibliotheque-de-prompts.md), [10 — TDD](10-tdd-et-implementation-par-tranches.md) |
| **PO / BA** | [19 — Guide par rôle](19-guide-par-role.md) | [11 — Documentation produite](11-documentation-produite-avec-l-ia.md) |
| **Sécurité / juridique / DPO** | [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) | [13 — Connecteurs](13-connecteurs-et-integrations.md), [modèle de charte d'usage](modeles/modele-charte-usage-ia.md) |
| **Nouvel arrivant** | [18 — Onboarding](18-onboarding.md) | Le parcours guide vers le reste |

---

## Plan du dossier

### Comprendre

| # | Document | Contenu |
|---|---|---|
| 01 | [Vision et principes](01-vision-et-principes.md) | Pourquoi, ce que l'IA apporte ou non, les 15 principes (P1-P15) et les 6 règles d'organisation (G1-G6) |
| 02 | [Lexique](02-lexique.md) | Tous les termes, expliqués simplement |
| 03 | [Architecture de référence](03-architecture-de-reference.md) | Dépôt de doctrine, distribution, agents, skills, harnais, connecteurs, délégation, permissions |

### Référence

| # | Document | Contenu |
|---|---|---|
| 04 | [Catalogue des agents](04-catalogue-des-agents.md) | Les 22 agents recommandés : fiche détaillée, droits, délégation, par où commencer |
| 05 | [Catalogue des skills](05-catalogue-des-skills.md) | Méthodes, canons, gabarits de stack, plateforme, docs, diagrammes ; comment les écrire et les instancier |
| 13 | [Connecteurs et intégrations](13-connecteurs-et-integrations.md) | Brancher ticketing, wiki, forge, CI ; règles d'écriture vers l'extérieur ; authentification |

### Faire

| # | Document | Contenu |
|---|---|---|
| 06 | [Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) | Le parcours complet, les gates humains, le RACI, les variantes, un exemple raconté |
| 07 | [Guide pratique du développeur](07-guide-pratique-du-developpeur.md) | Situations, gestes, validations, lecture des sorties, erreurs fréquentes, checklists |
| 08 | [Bibliothèque de prompts](08-bibliotheque-de-prompts.md) | Prompts prêts à copier, variantes, anti-exemples |
| 09 | [Revue de code assistée](09-revue-de-code-assistee.md) | Le protocole complet : postures, périmètre, doctrine, dimensions, matrice, sévérité, lots, publication, correction |
| 10 | [TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md) | Loi d'airain, tranches verticales, coordinateur → implementer → relecteurs, traçabilité |
| 11 | [Documentation produite avec l'IA](11-documentation-produite-avec-l-ia.md) | Arborescence documentaire, specs, ADR, analyses, migrations, rapports, diagrammes |
| 12 | [Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md) | Commits, branches, PR, `Corrige:`, stratégie de merge, outillage |

### Encadrer

| # | Document | Contenu |
|---|---|---|
| 14 | [Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) | Risques et parades, données interdites, secrets, injection de prompt, RGPD, AI Act, incidents |
| 15 | [Mise en place technique](15-mise-en-place-technique.md) | Installer un poste et un dépôt, réglages recommandés, vérifications |
| 16 | [FAQ et dépannage](16-faq-et-depannage.md) | Questions fréquentes, symptômes et solutions |
| 17 | [Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md) | Ce qui échoue classiquement, et l'audit de cohérence périodique de votre dispositif |

### Déployer et piloter

| # | Document | Contenu |
|---|---|---|
| 20 | [Feuille de route d'adoption](20-feuille-de-route-d-adoption.md) | Modèle de maturité, phases, pilote, conduite du changement, budget |
| 21 | [Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md) | Rôles, dépôt de doctrine, versioning, évaluations, processus d'évolution |
| 22 | [Mesure et amélioration continue](22-mesure-et-amelioration-continue.md) | Indicateurs, tableau de bord, évaluations des agents, ROI, rituels |
| 23 | [Choisir son outillage](23-choisir-son-outillage.md) | Grille de critères sans parti pris de fournisseur |
| 24 | [Méthodologies de référence](24-methodologies-de-reference.md) | Situer le guide parmi les méthodologies publiques proches et les pratiques classiques ; ce qu'on peut leur emprunter |

### Apprendre

| # | Document | Contenu |
|---|---|---|
| 18 | [Onboarding](18-onboarding.md) | Parcours de 5 jours, exercices, quiz, formation d'équipe |
| 19 | [Guide par rôle](19-guide-par-role.md) | Ce que l'IA change pour chaque profil |

### Modèles prêts à copier

Voir [modeles/README.md](modeles/README.md) : 21 gabarits (triage, plan de tranches, PR, rapport de revue, finding, matrice, post de lot, réponse à un fil, ticket issu de revue, fichier de correction, user story, brainstorm, ADR, spec technique, note de migration, agent, skill, fichier d'instructions du dépôt, charte d'usage, rétrospective de pilote, registre de doctrine).

---

## Vue d'ensemble du dispositif

```mermaid
---
config:
  layout: dagre
---
flowchart LR
    subgraph CADRAGE["Cadrage"]
        direction TB
        SW["story-writer"]:::tech
        SPW["spec-writer"]:::tech
        BRS["brainstorm"]:::tech
    end
    subgraph PREP["Préparation"]
        direction TB
        TT["ticket-triage<br/>lecture seule"]:::tech
    end
    subgraph IMPL["Implémentation"]
        direction TB
        FI["feature-implement"]:::tech
        BF["bug-fix"]:::tech
        IMP["implementer"]:::tech
    end
    subgraph LOCAL["Avant la PR"]
        direction TB
        SR["self-review"]:::tech
    end
    subgraph REVUE["Revue formelle"]
        direction TB
        RC["review-coordinator"]:::tech
        WK["review-back · review-front · review-tests<br/>review-security · review-architecture<br/>review-integration · review-platform"]:::tech
        RF["review-fix"]:::tech
    end
    subgraph CAMP["Campagnes"]
        direction TB
        BH["bug-hunter"]:::tech
        RA["repo-audit · portfolio-audit"]:::tech
    end
    subgraph PLAT["Plateforme"]
        direction TB
        CI["ci-change"]:::tech
        OPS["ops-change"]:::tech
    end

    H(["Humain : valide,<br/>commite, publie"]):::actor
    DOC[("Dépôt de doctrine<br/>versionné")]:::store

    CADRAGE --> PREP --> H
    H --> IMPL --> LOCAL --> H
    H --> REVUE --> H
    FI --> IMP
    BF --> IMP
    RF --> IMP
    RC --> WK
    CAMP --> WK
    DOC -.->|"agents + skills<br/>épinglés par projet"| H

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
```

**Légende** : violet = agent IA · jaune = gestes humains entre chaque phase · vert = doctrine versionnée qui alimente tout le dispositif.

---

## Comment utiliser ce guide dans votre entreprise

1. **Lire** 01, 03 et 20 pour décider si et comment vous lancez la démarche.
2. **Copier** le dossier dans votre base documentaire ou votre dépôt de doctrine.
3. **Remplacer** l'exemple fictif (Exemplia, Atlas, `PROJ-123`) par vos propres exemples au fil de l'eau.
4. **Trancher** les décisions signalées dans chaque section « Adapter à votre contexte » et les consigner dans un [registre de doctrine](modeles/modele-registre-doctrine.md).
5. **Instancier** les skills de stack pour vos technologies ([05](05-catalogue-des-skills.md)).
6. **Démarrer petit** : un pilote sur une équipe et un dépôt ([20](20-feuille-de-route-d-adoption.md)), avec un sous-ensemble d'agents ([04](04-catalogue-des-agents.md)).
7. **Mesurer et faire évoluer** ([22](22-mesure-et-amelioration-continue.md), [21](21-gouvernance-de-la-doctrine.md)).

---

## Faire vivre ce guide

- Il **décrit** une doctrine ; il ne la **remplace** pas. Le comportement des agents se change dans le dépôt de doctrine (G1).
- Toute évolution passe par une PR mono-sujet, relue par le propriétaire de la doctrine.
- Dater les documents modifiés ; consigner les décisions dans le registre.
- Ne rien affirmer d'invérifiable ; dire explicitement ce qui relève d'un choix local.

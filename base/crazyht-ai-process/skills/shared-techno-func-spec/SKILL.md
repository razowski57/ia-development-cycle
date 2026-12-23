---
name: shared-techno-func-spec
description: Structure de sortie pour les spécifications technico-fonctionnelles (features métier, domaines, modules applicatifs). Ce template est utilisé par les skills retro-spec-feature et tech-spec-from-ba. Se déclenche aussi quand l'utilisateur demande "comment structurer une spec fonctionnelle", "template de spec feature", "format de spec technico-fonctionnelle".
---

# Template — Spécification Technico-Fonctionnelle

Ce skill définit la **structure de sortie** pour documenter une feature métier ou un module fonctionnel. Il ne contient pas de workflow d'analyse — c'est le rôle des skills `retro-spec-feature` et `tech-spec-from-ba` qui appellent ce template.

## Principes

- Le document doit être lisible par un **PO/BA** (partie fonctionnelle) ET par un **développeur** (partie technique)
- Chaque exigence fonctionnelle est tracée vers son implémentation technique
- Les règles métier sont formalisées en pseudo-code ou conditions
- Langue : **français** pour le texte, **anglais** pour le code et les noms techniques

## Structure du document

Le document de sortie suit cette structure (sections 1 à 12). Toutes les sections sont obligatoires sauf la section 12 (Questions/Hypothèses) qui est toujours incluse mais peut être vide si tout est résolu.

### Section 1 — Contexte et périmètre

```markdown
# {Nom de la feature / module}

## 1. Contexte et périmètre

### 1.1 Objectif métier
{Quel besoin métier cette feature adresse. Valeur pour l'utilisateur final.}

### 1.2 Périmètre fonctionnel
{Ce qui est inclus et EXCLU de cette feature.}

### 1.3 Acteurs
{Qui interagit avec cette feature (rôles utilisateur, systèmes externes).}

### 1.4 Document source
{Référence au document BA/PO, user stories, ou code source analysé.}
```

### Section 2 — Modèle de domaine

```markdown
## 2. Modèle de domaine

### 2.1 Entités
| Entité | Type | Description |
|--------|------|-------------|
| {Entité} | Aggregate Root / Entity / Value Object | {description} |

### 2.2 Relations
{Générer les diagrammes nécessaires : Mermaid `erDiagram` pour le MCD (skill `mermaid-erd`), Mermaid `sequenceDiagram`/`flowchart` pour les flux, ou `excalidraw-diagram` pour les schémas visuels complexes.}

### 2.3 StronglyTypedIds
| Id | Type sous-jacent | Entité |
|----|-----------------|--------|
| {Entity}Id | Guid | {Entity} |

### 2.4 Invariants de domaine
{Règles qui doivent TOUJOURS être vraies dans le domaine.}
```

### Section 3 — Règles métier

```markdown
## 3. Règles métier

### RG-001: {Nom de la règle}
- **Description** : {Ce que la règle impose}
- **Condition** : `SI {condition} ALORS {action} SINON {erreur}`
- **Cas limites** : {Cas particuliers à gérer}
- **Source** : {Référence au document BA ou au code}

### RG-002: {Nom de la règle}
...
```

> **Règle** : chaque règle métier a un identifiant unique (RG-XXX) pour la traçabilité.

### Section 4 — Vue implémentation (CQRS)

```markdown
## 4. Vue implémentation

### 4.1 Commands (écritures)
| Command | Handler | Description | Règles métier |
|---------|---------|-------------|---------------|
| Create{Entity}Command | Create{Entity}CommandHandler | {description} | RG-001, RG-003 |

### 4.2 Queries (lectures)
| Query | Handler | Description |
|-------|---------|-------------|
| Get{Entity}Query | Get{Entity}QueryHandler | {description} |
| List{Entity}Query | List{Entity}QueryHandler | Pagination + filtrage |

### 4.3 Validators
| Validator | Command/Query | Règles validées |
|-----------|---------------|-----------------|
| Create{Entity}CommandValidator | Create{Entity}Command | RG-001: nom requis |
```

> **Règle** : chaque handler est mappé vers les règles métier qu'il implémente (traçabilité RG-XXX).

### Section 5 — Parcours utilisateur

```markdown
## 5. Parcours utilisateur

### 5.1 Happy path
{Description étape par étape du flux normal.}

### 5.2 Cas d'erreur
| Étape | Erreur | Code | Message utilisateur |
|-------|--------|------|---------------------|
| Validation nom | Nom vide | REQUIRED | "Le nom est requis" |

### 5.3 Cas alternatifs
{Flux alternatifs (ex: utilisateur annule, timeout, etc.).}
```

### Section 6 — Contrats d'API

```markdown
## 6. Contrats d'API

### 6.1 Endpoints
| Méthode | Route | Command/Query | Succès | Erreurs |
|---------|-------|---------------|--------|---------|
| GET | /api/{resource}/{id} | Get{Entity}Query | 200 | 404 |
| POST | /api/{resource}/list | List{Entity}Query | 200 | 400 |
| POST | /api/{resource} | Create{Entity}Command | 201 | 400, 409 |

### 6.2 Requêtes / Réponses
{Exemples JSON pour chaque endpoint.}
```

### Section 7 — Schéma de données

```markdown
## 7. Schéma de données

### 7.1 Tables
| Table | Colonnes principales | Relations |
|-------|---------------------|-----------|
| {Entities} | Id, Name, Status, SiteId | FK → {Related} |

### 7.2 Migrations
{Migrations EF Core nécessaires.}

### 7.3 Données de référence
{Données de seed à créer.}
```

### Section 8 — Intégrations et messaging (si applicable)

```markdown
## 8. Intégrations

### 8.1 APIs externes
{Services externes appelés, contrats, timeout, retry.}

### 8.2 Événements
| Event | Publisher | Subscriber | Payload |
|-------|-----------|------------|---------|
| {Entity}Created | {Domain} | {Consumer} | { id, name } |

### 8.3 Notifications
{Emails, push notifications, webhooks.}
```

### Section 9 — Matrice de cas (scénarios)

```markdown
## 9. Matrice de cas

| # | Scénario | Entrée | Sortie attendue | Règle |
|---|----------|--------|-----------------|-------|
| 1 | Création valide | { name: "Test" } | 201 + id | — |
| 2 | Nom manquant | { name: "" } | 400 + REQUIRED | RG-001 |
| 3 | Doublon | { name: "Existant" } | 409 + CONFLICT | RG-002 |
```

### Section 10 — Scénarios de test

```markdown
## 10. Scénarios de test

### 10.1 Tests unitaires
{Dérivés des règles métier (1 test par RG minimum).}

### 10.2 Tests d'intégration
{Dérivés des parcours utilisateur.}

### 10.3 Critères d'acceptation
{Dérivés du document BA ou des user stories.}
```

### Section 11 — Matrice de traçabilité

```markdown
## 11. Traçabilité

| Exigence BA | Règle métier | Command/Query | Endpoint | Test |
|-------------|-------------|---------------|----------|------|
| US-001 | RG-001 | CreateEntityCommand | POST /api/entity | TC-001 |
```

> **Règle** : chaque exigence du document source doit apparaître dans cette matrice.

### Section 12 — Questions ouvertes et hypothèses

```markdown
## 12. Questions ouvertes

| # | Question | Contexte | Impact | Statut |
|---|----------|----------|--------|--------|
| Q-001 | {question} | {pourquoi c'est important} | {impact si non résolu} | Ouvert |

## Hypothèses prises
| # | Hypothèse | Justification |
|---|-----------|---------------|
| H-001 | {hypothèse} | {pourquoi on assume ça} |
```

## Règles de rédaction

- Chaque règle métier a un identifiant unique (RG-XXX)
- Chaque question a un identifiant unique (Q-XXX)
- La matrice de traçabilité doit couvrir 100% des exigences du document source
- Les cas d'erreur sont documentés avec le code et le message utilisateur
- Les exemples JSON sont conformes aux conventions API (voir skill `api-design`)
- Marquer les sections non applicables avec "N/A — {justification}"

## Notes

- Ce template est auto-suffisant — pas de fichier de référence séparé nécessaire
- Pour des exemples concrets, consulter les specs existantes dans `docs/specs/` du projet cible
- Les contrats API doivent être conformes au skill `api-design` (RFC 7807, conventions de routage)
- Les diagrammes utilisent skill `mermaid-erd` (MCD), skill `mermaid-diagram` (flowchart/séquence/class/state avec comparaison multi-layout), ou `excalidraw-diagram` (schémas visuels complexes)

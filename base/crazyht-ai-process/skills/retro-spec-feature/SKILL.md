---
name: retro-spec-feature
description: Rétro-spécifier une feature métier/fonctionnelle existante en analysant le code source et en produisant une spec technico-fonctionnelle complète. Utilise ce skill quand l'utilisateur veut documenter une feature existante, comprendre un flux métier codé, ou créer la spec d'un module déjà implémenté. Se déclenche aussi pour "documente cette feature", "rétro-spec fonctionnelle", "fais la spec du module KYC", "reverse engineer cette feature".
---

# Rétro-Spécification de Feature Métier

Ce skill analyse une feature métier **existante** dans le code source et produit une spécification technico-fonctionnelle en utilisant le template `shared-techno-func-spec`.

## Prérequis

- Accès au code source du vertical slice / module à analyser
- Lire les specs existantes et les documents BA si disponibles

## Workflow

### Étape 1 — Cadrage

1. Identifier le domaine / vertical slice à documenter
2. Délimiter le périmètre fonctionnel (quelles features du domaine ?)
3. Confirmer avec l'utilisateur

### Étape 2 — Analyse du code

Utiliser l'agent `agents/feature-analyzer.md` pour scanner le domaine :

1. **Entités** — extraire les entités du domaine, leurs propriétés, leurs relations
2. **Commands** — lister toutes les commandes (écritures), leurs paramètres
3. **Queries** — lister toutes les queries (lectures), leurs paramètres
4. **Handlers** — analyser la logique métier de chaque handler
5. **Validators** — extraire les règles de validation
6. **Endpoints** — mapper les routes API vers les commands/queries
7. **Configurations EF** — analyser le schéma de données

### Étape 3 — Extraction des règles métier

Pour chaque handler et validator :
1. Identifier les conditions métier (`if`, `switch`, validations)
2. Formaliser en règles RG-XXX avec la notation `SI ... ALORS ... SINON`
3. Identifier les cas limites et les comportements implicites
4. Tracer chaque règle vers le code source (fichier:ligne)

### Étape 3b — Diagrammes

Générer les diagrammes nécessaires :
- **MCD / ERD** → skill `mermaid-erd`
- **Séquences / flux** → skill `mermaid-diagram` (flowchart, sequenceDiagram — comparaison multi-layout obligatoire)
- **Schémas visuels complexes** → skill `excalidraw-diagram`

### Étape 4 — Reconstitution des parcours

1. Identifier les flux principaux (happy path) depuis les endpoints
2. Reconstituer les cas d'erreur depuis les Result.Failure et les validators
3. Identifier les intégrations (events, APIs externes, notifications)

### Étape 5 — Rédaction

Utiliser le template `shared-techno-func-spec` pour structurer le document :
- Remplir chaque section avec les informations extraites
- La matrice de traçabilité lie les règles métier aux handlers et endpoints
- La matrice de cas couvre le happy path + chaque erreur identifiée

### Étape 6 — Validation

1. Présenter le document à l'utilisateur
2. Identifier les comportements implicites non documentés
3. Lister les questions ouvertes (logique métier ambiguë, cas non gérés)

## Output

Fichier Markdown dans `docs/specs/{feature-name}.md` suivant la structure du template `shared-techno-func-spec`.

## Agents

- `agents/feature-analyzer.md` — agent spécialisé pour l'analyse d'un vertical slice

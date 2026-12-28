---
name: migration-note
description: Rédiger une note de migration technique complète couvrant backend, frontend, infrastructure et configuration. Utilise ce skill pour des upgrades de version (runtime, librairie, framework), des changements d'architecture (remplacement de composant), ou des migrations de données. Se déclenche aussi pour "note de migration", "upgrade .NET", "migration", "remplacement Keycloak", "changement de lib", "breaking changes", "analyse d'impact".
---

# Note de Migration Technique

Skill de rédaction de notes de migration technique couvrant **exhaustivement** toutes les couches impactées.

## Principes

1. **Exhaustivité** — chaque couche doit être inspectée minutieusement : backend (.NET), frontend (React), infrastructure (K8s/Helm/CI), configuration, données
2. **Pas de raccourci** — ne pas supposer qu'une couche n'est pas impactée sans l'avoir vérifiée
3. **Avant/Après** — chaque changement de code montre l'état avant et après
4. **Rollback** — toujours documenter la procédure de retour arrière
5. **Vérifiable** — chaque étape a un critère de validation

## Types de migration

| Type | Exemples | Focus |
|------|----------|-------|
| **Upgrade de version** | .NET 9→10, React 18→19, EF Core 9→10 | Breaking changes, API deprecated, nouveaux patterns |
| **Remplacement de composant** | Keycloak→ADFS, PostgreSQL→SQL Server | Contrats d'interface, configuration, migration de données |
| **Changement d'architecture** | Monolithe→microservices, REST→gRPC | Impact structurel, communication, déploiement |
| **Upgrade de librairie** | MediatR→custom, FluentValidation→custom | Signatures, patterns, registration DI |
| **Migration de données** | Schéma DB, format de données | Scripts, rollback, données existantes |

## Workflow

### Étape 1 — Cadrage

1. Identifier le type de migration
2. Identifier la version/composant source et cible
3. Définir le périmètre (quels projets, quels modules)
4. Estimer la criticité (Faible/Moyenne/Haute/Critique)

### Étape 2 — Recherche

1. Lire les **release notes** / changelog de la version cible
2. Identifier les **breaking changes** documentés
3. Lire les **guides de migration** officiels
4. Vérifier les **dépendances transitives** impactées

### Étape 3 — Analyse d'impact exhaustive

> **CRITIQUE** : chaque section ci-dessous DOIT être inspectée. Si une section n'est pas impactée, le documenter explicitement avec "Non impacté — {justification}".

#### 3.1 Backend (.NET)

- [ ] **Packages NuGet** — versions à upgrader, packages deprecated, nouveaux packages
- [ ] **Code source** — APIs deprecated, signatures modifiées, patterns obsolètes
- [ ] **Configuration** — appsettings, Options pattern, variables d'environnement
- [ ] **DI Registration** — services modifiés, lifetimes changés
- [ ] **Entity Framework** — migrations, conventions, providers
- [ ] **Mediator / Pipeline** — handlers, decorators, validators
- [ ] **Tests** — frameworks, assertions, mocks à adapter
- [ ] **Build** — Directory.Build.props, target framework, analyzers

#### 3.2 Frontend (React)

- [ ] **Packages npm** — versions à upgrader, packages deprecated
- [ ] **Code source** — APIs React deprecated, hooks modifiés, patterns obsolètes
- [ ] **Build / Tooling** — Vite, TypeScript, ESLint config
- [ ] **Tests** — Vitest, RTL, Playwright adaptations

#### 3.3 Infrastructure

- [ ] **Docker** — images de base, multi-stage build
- [ ] **Helm charts** — values, templates, dependencies
- [ ] **Helmfile** — releases, environnements
- [ ] **CI/CD Pipeline** — jobs, stages, variables, cache
- [ ] **Kubernetes** — manifests, probes, resources

#### 3.4 Configuration & Secrets

- [ ] **appsettings.json** — clés ajoutées/supprimées/renommées
- [ ] **Variables d'environnement** — nouvelles variables requises
- [ ] **Secrets** — rotation nécessaire, format changé
- [ ] **Feature flags** — flags à ajouter/retirer

#### 3.5 Données

- [ ] **Migrations DB** — schéma, colonnes, index
- [ ] **Données existantes** — transformation, nettoyage
- [ ] **Seed data** — données de référence à mettre à jour

### Étape 4 — Rédaction des changements de code

Pour chaque modification identifiée :
1. Montrer le code **Avant**
2. Montrer le code **Après**
3. Expliquer la **justification**
4. Lister les **fichiers impactés** (ou le pattern de recherche)

### Étape 5 — Plan d'exécution

1. Identifier les **prérequis bloquants** hors équipe dev/devops (infra, sécurité, métier) — les lister en premier avec checkboxes
2. Lister uniquement les **étapes dev/devops** (pas les tâches métier/QA/infra externes)
3. Ordonner par dépendance (chaque étape référence ses prérequis)
4. Documenter les **notes de déploiement** — différences entre dev local et les autres environnements (staging/preprod/prod sont similaires entre eux, seul le dev local peut différer)
5. Identifier le point de non-retour
6. Inclure des **diagrammes** quand ils aident à comprendre l'impact : skill `mermaid-erd` pour les MCD, skill `mermaid-diagram` pour les flowchart/séquence/class/state (avec comparaison multi-layout obligatoire), ou `excalidraw-diagram` pour les schémas visuels complexes

### Étape 6 — Validation

Présenter la note à l'utilisateur. Vérifier :
- Chaque couche a été inspectée (pas de "TODO" restant)
- Les changements de code sont avant/après
- Le rollback est documenté
- Les critères de validation sont vérifiables

## Output

Le rapport suit la structure de `references/migration-note-template.md`.

| Élément | Détail |
|---------|--------|
| **Format** | Markdown (.md) |
| **Langue** | Français (texte), anglais (code) |
| **Emplacement** | `docs/migrations/{date}-{titre}.md` |
| **Contenu** | Contexte, analyse d'impact exhaustive, changements de code avant/après, plan d'exécution, rollback, critères de validation |

## Références

- `references/migration-note-template.md` — template du document de sortie

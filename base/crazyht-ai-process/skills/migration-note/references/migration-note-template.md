# Template — Note de Migration Technique

## Structure du document

````markdown
# Note de migration — {Titre}

## Informations

| Champ | Valeur |
|-------|--------|
| **Date** | {YYYY-MM-DD} |
| **Auteur** | {nom ou "Claude"} |
| **Type** | {Upgrade version / Remplacement composant / Changement architecture / Migration données} |
| **Source** | {version ou composant actuel} |
| **Cible** | {version ou composant cible} |
| **Criticité** | {Faible / Moyenne / Haute / Critique} |
| **Estimation** | {S / M / L / XL} |
| **Modules impactés** | {liste des modules/projets} |

## Contexte

### Situation actuelle
{Description de l'état actuel : versions, composants, architecture.}

### Motivation du changement
{Pourquoi cette migration est nécessaire : EOL, vulnérabilité, performance, fonctionnalité, compliance.}

### Cible
{Description de l'état visé après migration.}

### Références
- {Lien release notes / changelog}
- {Lien guide de migration officiel}
- {Tickets associés}

---

## Analyse d'impact

### Backend (.NET)

#### Packages NuGet
| Package | Version actuelle | Version cible | Breaking changes |
|---------|-----------------|---------------|-----------------|
| {Package} | {current} | {target} | {oui/non + détail} |

#### Code source
| # | Fichier / Pattern | Impact | Description |
|---|-------------------|--------|-------------|
| B-1 | {fichier ou pattern grep} | 🔴 Majeur / 🟡 Mineur | {ce qui change} |

#### Configuration
{Changements appsettings, Options, DI.}

#### Tests
{Adaptations nécessaires dans les tests.}

> **Si non impacté** : "Non impacté — {justification}"

### Frontend (React)

#### Packages npm
| Package | Version actuelle | Version cible | Breaking changes |
|---------|-----------------|---------------|-----------------|
| {Package} | {current} | {target} | {détail} |

#### Code source
| # | Fichier / Pattern | Impact | Description |
|---|-------------------|--------|-------------|
| F-1 | {fichier ou pattern} | 🔴 / 🟡 | {ce qui change} |

#### Build & Tooling
{Changements Vite, TypeScript, ESLint.}

> **Si non impacté** : "Non impacté — {justification}"

### Infrastructure

#### Docker
{Changements d'images de base, Dockerfile.}

#### Helm / Helmfile
{Changements de values, templates, releases.}

#### CI/CD Pipeline
{Changements de jobs, stages, variables.}

#### Kubernetes
{Changements de manifests, probes, resources.}

> **Si non impacté** : "Non impacté — {justification}"

### Configuration & Secrets

| Paramètre | Avant | Après | Action |
|-----------|-------|-------|--------|
| {clé} | {valeur actuelle} | {nouvelle valeur} | Ajouter / Modifier / Supprimer |

### Données

#### Migrations DB
{Scripts de migration, schéma, colonnes.}

#### Données existantes
{Transformation, nettoyage nécessaire.}

> **Si non impacté** : "Non impacté — {justification}"

---

## Risques

| # | Risque | Probabilité | Impact | Mitigation |
|---|--------|-------------|--------|------------|
| R-1 | {risque} | Faible / Moyenne / Haute | {impact} | {plan de mitigation} |

---

## Changements de code

### {B-1} — {Description du changement}

**Fichiers impactés** : {liste ou pattern grep}

**Avant** :
```csharp
// Code actuel
```

**Après** :
```csharp
// Code après migration
```

**Justification** : {Pourquoi ce changement est nécessaire.}

---

### {F-1} — {Description du changement}

**Fichiers impactés** : {liste ou pattern}

**Avant** :
```typescript
// Code actuel
```

**Après** :
```typescript
// Code après migration
```

**Justification** : {Pourquoi.}

---

## Plan d'exécution

### Prérequis bloquants (hors équipe dev/devops)

> ⚠️ **Avant de commencer**, les éléments suivants doivent être fournis :
>
> - [ ] {Prérequis externe 1 — ex: accès, credentials, configuration par une autre équipe}
> - [ ] {Prérequis externe 2}

### Étapes dev/devops

| # | Étape | Prérequis |
|---|-------|-----------|
| 1 | {étape} | Prérequis bloquants |
| 2 | {étape} | Étape 1 |

> **Note** : ce plan ne contient que les tâches dev/devops. Les tâches métier, QA, ou infrastructure externes sont des prérequis bloquants listés ci-dessus.

### Notes de déploiement

> ⚠️ **Points d'attention pour le déploiement** :
>
> - {Prérequis à répliquer du dev local vers les autres environnements}
> - {Différences entre le dev local et les autres environnements (staging/preprod/prod sont similaires entre eux, sauf demande explicite)}
> - {Variables d'environnement spécifiques au dev local vs les autres}
> - {Ordre de déploiement — ex: backend avant frontend, migration avant API}

### Point de non-retour
{À quel moment le rollback n'est plus possible et pourquoi.}

---

## Rollback

### Procédure
1. {Étape de rollback}
2. {Étape de rollback}

### Prérequis pour le rollback
{Ce qui doit être en place pour pouvoir revenir en arrière.}

### Données après rollback
{Impact sur les données créées entre la migration et le rollback.}

---

## Critères de validation

### Post-migration
- [ ] {Test ou vérification pour confirmer le succès}
- [ ] {Health checks passent}
- [ ] {Smoke tests fonctionnels}

### Monitoring post-migration
- [ ] {Métriques à surveiller (latence, erreurs, CPU)}
- [ ] {Période de surveillance recommandée}
- [ ] {Seuils d'alerte}
````

## Règles de rédaction

- **Chaque section** de l'analyse d'impact est obligatoire — si non impacté, écrire "Non impacté — {justification}"
- **Avant/Après** pour chaque changement de code
- Les changements sont numérotés (B-1, F-1, I-1) et tracés vers l'analyse d'impact
- Le plan d'exécution est ordonné par dépendance
- Le rollback est toujours documenté, même si "pas de rollback possible"
- Les critères de validation sont des checkboxes vérifiables

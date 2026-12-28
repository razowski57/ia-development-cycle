---
name: devops-architecture
description: Concevoir la stratégie CI/CD, environnements, branching, secrets management et monitoring. Utilise ce skill quand l'utilisateur veut définir sa stratégie de déploiement, organiser ses environnements, choisir une stratégie de branching, ou concevoir le monitoring. Se déclenche aussi pour "stratégie CI/CD", "environnements", "branching", "secrets", "monitoring", "DevSecOps".
---

# Architecture DevSecOps

Skill de conception de la stratégie globale CI/CD et infrastructure. Ce skill **ne génère pas de pipelines** — il conçoit et documente les décisions. La génération est faite par les skills `gitlab-ci` et `k8s-deploy`. Le déploiement GitOps est géré par le skill `argocd`.

## Principes

1. **Infrastructure as Code** — tout est versionné, rien de manuel
2. **Shift-left security** — sécurité intégrée dès le développement, pas en fin de pipeline
3. **Environnements reproductibles** — dev = staging = prod (même images, même configs)
4. **Observabilité** — logs, traces, métriques dès le premier déploiement
5. **GitOps** — l'état désiré du cluster est déclaré dans Git, ArgoCD synchronise

## Environnements

### Stages standard

| Stage | Usage | Déclenchement | Données |
|-------|-------|---------------|---------|
| **dev** | Développement local | Aspire (containers locaux) + Aspire Dashboard (observabilité locale) | Seed automatique |
| **staging** | Intégration / QA | Push sur `develop` ou MR merge | Données de test |
| **preprod** | Validation métier | Tag ou promotion manuelle | Copie anonymisée de prod |
| **prod** | Production | Tag release | Données réelles |

> **Note** : les environnements staging, preprod et prod sont proches en configuration. Seul dev local (Aspire) diffère significativement.

### Promotion entre environnements

```
dev → staging → preprod → prod
       (auto)    (manuel)  (manuel + approval)
```

## Branching strategy

### Trunk-based avec feature branches

| Branche | Convention | Durée de vie | Merge vers |
|---------|-----------|-------------|------------|
| `main` | Protection : MR obligatoire | Permanente | — |
| `develop` | Branche d'intégration staging | Permanente | `main` via MR |
| `feat/{ticket}-{description}` | Feature branches | Court (< 1 semaine) | `develop` via MR |
| `fix/{ticket}-{description}` | Bugfix branches | Très court | `develop` via MR |
| `release/{version}` | Branches de release | Le temps de la stabilisation | `main` + tag |
| `hotfix/{ticket}` | Corrections urgentes | Très court | `main` + `release` |

### Règles

- Pas de commit direct sur `main` ou `develop` — toujours via MR
- MR requiert au moins 1 approval + pipeline vert
- Feature branches squash-mergées (1 commit par feature)
- Pas de branches longues (> 1 semaine = problème)
- **Messages, branches et MR : voir le skill `shared-git-conventions`** (Conventional Commits FR, branches `type/TICKET-description`, gabarit de MR), enforcé par `commitlint` + le job CI `commit-lint`.

## Registres d'artefacts

Deux options selon l'infrastructure du projet :

| Registre | Type | Usage |
|----------|------|-------|
| **Nexus Repository Manager** (self-hosted) | Docker, NuGet, Helm | Projets ACME Private Cloud |
| **GitLab Container Registry** | Docker | Alternative si pas de Nexus |

Nexus centralise : Docker Registry, NuGet Repository, Helm Repository, et sert de proxy pour NuGet.org / Docker Hub.

Authentification Nexus : **Project Access Tokens** avec scopes `docker`, `nuget`, `helm`.

### Docker tags

| Contexte | Format | Exemple |
|----------|--------|---------|
| Développement | `{branch}-{CI_PIPELINE_ID}` | `develop-12345` |
| Release | `{branch}-{CI_PIPELINE_ID}` | `release-1.2.0-67890` |
| Promotion prod | 4 tags simultanés (voir ci-dessous) | |

### Promotion production — multi-tags

Quand une image Staging est promue en production, elle reçoit 4 tags :

| Tag | Exemple | Usage |
|-----|---------|-------|
| Original build | `release-1.2.0-12389` | Traçabilité build |
| Semantic version | `v1.2.0` | Identification release |
| Production latest | `production` ou `latest-prod` | Référence courante |
| Date promotion | `prod-20260408` | Audit / historique |

### Rétention des artefacts

| Branche | Durée | Justification |
|---------|-------|---------------|
| `release/*` | **1 an** | Conformité réglementaire (CAA) |
| `develop` / `main` | 90 jours | Historique raisonnable |
| `feat/*` / `fix/*` | 30 jours | Nettoyage rapide |

## Secrets management

### Par environnement

| Environnement | Mécanisme |
|---------------|-----------|
| **dev** | `dotnet user-secrets` ou variables Aspire |
| **staging/preprod** | Variables CI/CD GitLab (protected + masked) |
| **prod** | HashiCorp Vault → External Secrets Operator → K8s Secrets |

### Règles

- JAMAIS de secrets dans le code source ou les configs versionnées
- Les variables CI/CD sensibles sont `masked` et `protected`
- **Production** : les secrets sont gérés par HashiCorp Vault, injectés dans K8s via External Secrets Operator (pas de secrets en clair dans les Helm values)
- Rotation des secrets planifiée
- Audit des accès aux secrets

## Monitoring & Observabilité

### Stack par environnement

| Couche | Dev local (Aspire) | Staging / Preprod / Prod |
|--------|-------------------|--------------------------|
| **Traces** | Aspire Dashboard | OpenTelemetry → Grafana Tempo → Grafana |
| **Logs** | Aspire Dashboard | OpenTelemetry → Grafana Loki → Grafana |
| **Métriques** | Aspire Dashboard | Prometheus → Grafana |
| **Alerting** | — | Grafana Alerting (seuils sur métriques et erreurs) |

### Règles

- OpenTelemetry configuré dans `Commons.ServiceDefaults`
- Chaque requête HTTP a un TraceId propagé
- Les logs sont structurés JSON (via LoggerMessage source-generated, pas de `Console.WriteLine`)
- Health checks sur tous les services (`/health/live`, `/health/ready`, `/health/startup`)
- Annotations Prometheus sur les pods K8s pour le scraping des métriques

## Rollback strategy

| Niveau | Mécanisme |
|--------|-----------|
| **Application** | ArgoCD rollback vers la révision précédente (`argocd app rollback`) |
| **Helm** | `helm rollback {release} {revision}` |
| **Database** | Migration reverse (si disponible) ou restore depuis backup |
| **Infrastructure** | Revert du commit Git (GitOps → ArgoCD re-sync automatique) |

Règles :
- Toujours documenter la procédure de rollback dans la note de migration (skill `migration-note`)
- Tester le rollback en preprod avant chaque release majeure
- Les migrations de données destructives (drop column, etc.) nécessitent un plan de rollback explicite

## Sécurité (Shift-left)

### Dans le pipeline

| Phase | Outil | Vérification |
|-------|-------|-------------|
| Build | **SonarQube** | SAST (analyseurs Roslyn, SonarAnalyzer) |
| Build | **Trivy** | Dependency scanning (vulnérabilités NuGet/npm) |
| Build | **Trivy** | Licence compliance scanning |
| Test | Tests dédiés | Tests de sécurité (injection, XSS) |
| Deploy | **Trivy** | Container scanning (images Docker) |
| Runtime | Applicatif | Rate limiting, CORS, JWT validation (Keycloak) |

### Licence compliance

Trivy scanne les licences des dépendances .NET (NuGet) et npm. Si Trivy ne couvre pas un cas :
- **npm** : `license-checker` en fallback
- **.NET** : `dotnet-delice` en fallback

### Standards de nommage

| Élément | Convention |
|---------|-----------|
| Jobs CI | `{action}-{target}` (ex: `build-api`, `test-frontend`) |
| Stages CI | `build`, `test`, `publish`, `deploy` |
| Namespaces K8s | `{app}-{env}` (ex: `acme-staging`) |
| Tags Docker | `{branch}-{CI_PIPELINE_ID}` (ex: `develop-12345`) |

## Database migration strategy

Les migrations EF Core sont exécutées par le projet `{Domain}.Migrator` :
- **dev** : migration automatique au démarrage via Aspire
- **staging** : migration exécutée par un init container K8s avant le déploiement de l'application
- **prod** : migration exécutée manuellement ou via un Job K8s avec approval

Voir les conventions détaillées dans le skill `dotnet-architecture` (section Projets Migrator).

## GitOps avec ArgoCD

ArgoCD surveille les repos Git et synchronise l'état du cluster K8s :
- Chaque environnement a un dossier ou un repo dédié avec les manifests Helm/Helmfile
- ArgoCD détecte les changements et applique automatiquement (staging) ou attend une approbation (prod)
- Le skill `argocd` gère la génération des manifests ArgoCD (Application, ApplicationSet, AppProject)

## Notes

- Ce skill est auto-suffisant — les décisions DevOps sont documentées via le template ADR du skill `dotnet-architecture` (`assets/templates/architecture-decision.md.tmpl`)
- Les feature flags ne sont pas encore en place — à évaluer si besoin (LaunchDarkly, Unleash, ou custom)

## Métriques de succès

### Qualité du code

| Métrique | Cible | Fréquence |
|----------|-------|-----------|
| Quality Gate SonarQube pass rate | >95% | Mensuel |
| Dette technique | Tendance décroissante | Mensuel |
| Code coverage | >70% (cible future) | Par build |

### Sécurité

| Métrique | Cible | Fréquence |
|----------|-------|-----------|
| CVEs CRITICAL non résolues | 0 | Continu |
| CVEs HIGH non résolues | <5 | Hebdomadaire |
| Temps moyen de correction | <14 jours | Mensuel |

## Source de référence

Ce skill est aligné avec le document `docs/source-documents/ACME-DevSecOps-Build-Process-v1.0.md`.

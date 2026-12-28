---
name: argocd
description: Concevoir et générer des manifests ArgoCD pour le déploiement GitOps sur Kubernetes. Utilise ce skill quand l'utilisateur veut configurer ArgoCD, créer une Application, un ApplicationSet, un AppProject, définir des sync policies, ou gérer le déploiement GitOps. Se déclenche aussi pour "ArgoCD", "GitOps", "Application manifest", "ApplicationSet", "sync policy", "auto-sync", "app-of-apps".
---

# ArgoCD — GitOps Deployment

Skill de conception et génération de manifests ArgoCD. Ce skill **génère les manifests ArgoCD** — la stratégie GitOps est définie dans le skill `devops-architecture`, les Helm charts dans `k8s-deploy`.

## Principes GitOps

1. **Git est la source de vérité** — l'état désiré du cluster est déclaré dans Git
2. **Réconciliation automatique** — ArgoCD détecte les drifts et re-synchronise
3. **Pull-based** — ArgoCD tire les changements depuis Git (pas de push depuis le CI)
4. **Audit trail** — chaque changement est un commit Git traçable

## Quand utiliser ce skill

| Besoin | Action |
|--------|--------|
| Nouvelle application à déployer | Créer une Application → `references/application-patterns.md` |
| Déployer plusieurs apps similaires | Créer un ApplicationSet → `references/applicationset-patterns.md` |
| Organiser les accès/repos | Créer un AppProject → `references/appproject-patterns.md` |
| Configurer la sync policy | Choisir auto/manual → voir tableau ci-dessous |
| Rollback | `argocd app rollback` ou revert du commit Git |
| Diagnostiquer un drift | `argocd app diff` ou dashboard ArgoCD |

## Structure des manifests

```
argocd/
├── projects/
│   └── acme.yaml              # AppProject (repos autorisés, namespaces, RBAC)
├── applications/
│   ├── acme-api-staging.yaml  # Application par env
│   ├── acme-api-prod.yaml
│   └── acme-frontend-staging.yaml
├── applicationsets/
│   └── acme-apps.yaml         # ApplicationSet (génère les apps par env)
└── README.md                   # Documentation du setup ArgoCD
```

## Sync policies par environnement

| Environnement | Sync | Prune | Self-heal | Approval |
|---------------|------|-------|-----------|----------|
| **staging** | Auto | Oui | Oui | Non |
| **preprod** | Manuel | Oui | Non | Non |
| **prod** | Manuel | Oui | Non | Oui (via GitLab MR) |

**Ce qui est acceptable en dev ne l'est pas en prod.** `automated` + `prune` + `selfHeal` sur la
**prod se signale toujours** : `prune: true` automatique peut supprimer des ressources non
réconciliées, `selfHeal: true` écrase un correctif d'urgence appliqué à la main pendant un incident.
En prod, sync manuel + approval MR, sauf justification explicite assumée.

> **Pattern réel Acme (alternative assumée)** : la plateforme Acme tourne en
> `automated` + `prune` + `selfHeal` **sur tous les environnements**, et place la
> barrière non pas dans un `sync: manual` mais dans la **PR sur `main`** (revue +
> gates CI) et le flag `enabled` d'`environments.yaml`. Les deux modèles sont
> valides : régulé (sync manuel prod) vs PR-as-gate (Acme). Détails, sync-waves,
> AppProject par blast-radius et générateurs per-env →
> `references/acme-platform-conventions.md`.

## Points de vigilance par champ

| Champ | Risque | Garde-fou |
|-------|--------|-----------|
| `syncPolicy.automated` (prune + selfHeal) en prod | Suppression auto / écrasement d'un hotfix | Sync manuel en prod, ou décision tracée |
| `targetRevision: HEAD` / branche flottante | Le cluster suit une branche qui bouge → déploiement non déterministe en prod | **Pinner** : tag (`v1.4.2`) ou commit SHA en prod ; `develop` toléré en staging seulement |
| `ignoreDifferences` large | Masque de la **dérive réelle** : on ne voit plus l'OutOfSync | Cibler un champ précis (ex. `replicas` géré par HPA), jamais un bloc entier |
| `sync-wave` absente sur des dépendances | Migration DB ou CRD appliquée après l'app qui en dépend → échec | Ordonner avec `argocd.argoproj.io/sync-wave` (voir `references/application-patterns.md`) |
| Champ immuable côté ressource gérée | Sync échoue ou recrée la ressource (downtime/perte de données) | Voir skill `k8s-deploy` (§ champs immutables) |
| Structure **app-of-apps** | Une app racine mal cadrée propage prune/selfHeal aux enfants | Policy de l'app racine = la plus stricte des enfants |

**Secrets hors Git** — rappel : les secrets passent par Vault/ESO (skill `k8s-deploy`), jamais dans
les manifests ArgoCD ni les `helm.parameters`. Voir le canon `shared-security-checklist`.

## Conventions

- **1 Application = 1 Helm chart** — chaque chart dans `charts/` a son Application ArgoCD correspondante
- **ArgoCD déploie, Helmfile teste** — ArgoCD est le mécanisme de déploiement en staging/preprod/prod. Helmfile reste utile pour les tests locaux et le `helmfile diff` avant commit
- **Namespace dédié** pour ArgoCD (`argocd`) — les Applications sont dans ce namespace mais déploient dans les namespaces cibles
- **Labels standardisés** — `app.kubernetes.io/part-of: acme`, `environment: {env}`
- **Source = repo Git** — jamais de Helm repo externe direct, toujours via le repo Git du projet
- **Secrets hors Git** — les secrets sont dans Vault via External Secrets Operator (voir skill `k8s-deploy`), jamais dans les manifests ArgoCD

## Intégration avec le CI/CD

Le pipeline GitLab CI **ne déploie pas directement** sur K8s. Il :
1. Build les images Docker et les push au registry
2. Met à jour le tag d'image dans les values Helm (commit dans le repo GitOps)
3. ArgoCD détecte le changement et synchronise

Pour les détails du pipeline → skill `gitlab-ci`
Pour les Helm charts → skill `k8s-deploy`

## Commandes de diagnostic

```bash
# Status d'une application
argocd app get acme-api-staging

# Diff entre Git et cluster
argocd app diff acme-api-staging

# Sync manuelle
argocd app sync acme-api-staging

# Rollback à la révision précédente
argocd app rollback acme-api-staging

# Lister les applications d'un projet
argocd app list -p acme
```

## Red flags (signaux d'alarme — t'arrêter)

- `syncPolicy.automated` avec `prune: true` et/ou `selfHeal: true` sur une Application **prod** sans justification tracée.
- `targetRevision` non pinné (`HEAD`, branche flottante) sur preprod/prod.
- `ignoreDifferences` couvrant un bloc large — il masque de la dérive au lieu de la révéler.
- Une dépendance ordonnée (migration, CRD, secret) **sans** `sync-wave` → ordre de sync non garanti.
- Un secret en clair dans un manifest Application ou un `helm.parameters`.
- App-of-apps dont l'app racine est plus permissive que ce que ses enfants tolèrent.

## Vérification (preuves exigées avant de dire « prêt »)

1. La **policy par environnement** est confirmée explicitement : prod en manuel/approval, auto réservé au non-prod (ou écart assumé et tracé).
2. `targetRevision` est **pinné** sur preprod/prod (tag ou SHA), pas une branche.
3. Chaque `ignoreDifferences` est ciblé sur un champ précis et son **intention est confirmée** (sinon il masque de la dérive).
4. Les dépendances ont leur `sync-wave` ; l'ordre de déploiement est vérifié.
5. Aucun secret dans les manifests ; Vault/ESO seule source.
6. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

## Références

- `references/acme-platform-conventions.md` — **conventions réelles Acme** : single source of truth `environments.yaml`, sync-waves, AppProject par blast-radius, générateurs per-env/tenant, golden cases
- `references/application-patterns.md` — manifests Application avec Helm source
- `references/applicationset-patterns.md` — ApplicationSet avec generators (list, git, matrix)
- `references/appproject-patterns.md` — AppProject avec RBAC, repos, namespaces
- Pour la stratégie GitOps globale → skill `devops-architecture`
- Pour les Helm charts → skill `k8s-deploy`
- Pour les pipelines CI → skill `gitlab-ci`

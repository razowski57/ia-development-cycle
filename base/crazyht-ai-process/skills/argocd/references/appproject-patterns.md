# Patterns — AppProject ArgoCD

## AppProject pour ACME

```yaml
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: acme
  namespace: argocd
spec:
  description: Projet ACME-ACME — applications backend et frontend

  # Repos Git autorisés
  sourceRepos:
    - https://gitlab.example.com/acme/acme-acme.git
    - https://gitlab.example.com/acme/acme-infra.git

  # Namespaces de destination autorisés
  destinations:
    - server: https://kubernetes.default.svc
      namespace: acme-staging
    - server: https://kubernetes.default.svc
      namespace: acme-preprod
    - server: https://kubernetes.default.svc
      namespace: acme-prod

  # Types de ressources autorisés (whitelist)
  clusterResourceWhitelist:
    - group: ''
      kind: Namespace

  # Types de ressources refusés dans les namespaces
  namespaceResourceBlacklist:
    - group: ''
      kind: ResourceQuota
    - group: ''
      kind: LimitRange

  # RBAC — rôles au niveau du projet
  roles:
    - name: deployer
      description: Peut sync/rollback les applications du projet
      policies:
        - p, proj:acme:deployer, applications, sync, acme/*, allow
        - p, proj:acme:deployer, applications, action/*, acme/*, allow
      groups:
        - acme-deployers  # Groupe LDAP/OIDC

    - name: viewer
      description: Peut voir les applications (read-only)
      policies:
        - p, proj:acme:viewer, applications, get, acme/*, allow
      groups:
        - acme-developers

  # Notifications Orphaned Resources
  orphanedResources:
    warn: true
```

## Règles

- **1 AppProject par produit/équipe** — `acme` pour toute la stack ACME-ACME
- **`sourceRepos` restrictif** — seuls les repos Git de l'équipe sont autorisés. Jamais de wildcard `*`
- **`destinations` restrictif** — lister explicitement les namespaces autorisés par environnement
- **`clusterResourceWhitelist`** — limiter les ressources cluster-wide que les Applications peuvent créer (Namespace est souvent le seul besoin)
- **`namespaceResourceBlacklist`** — empêcher les Applications de modifier les quotas/limites (gérés par les admins K8s)
- **RBAC via `roles`** — mapper sur les groupes OIDC (Keycloak) ou LDAP
- **`orphanedResources.warn`** — alerter quand des ressources existent dans le namespace mais ne sont pas gérées par ArgoCD

## AppProject default

Le projet `default` d'ArgoCD ne doit **jamais** être utilisé en production. Toutes les Applications doivent être dans un AppProject dédié avec des restrictions explicites.

## Intégration Keycloak

ArgoCD peut être configuré pour utiliser Keycloak comme fournisseur OIDC :
- Les groupes Keycloak sont mappés aux rôles AppProject
- L'authentification SSO est transparente pour les développeurs via le dashboard ArgoCD
- La configuration OIDC est dans le ConfigMap `argocd-cm` (hors scope de ce skill — configuration admin)

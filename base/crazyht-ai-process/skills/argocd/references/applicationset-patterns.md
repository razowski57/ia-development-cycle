# Patterns — ApplicationSet ArgoCD

## ApplicationSet avec List Generator (multi-environnement)

Génère une Application par environnement à partir d'une liste explicite :

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: acme-api
  namespace: argocd
spec:
  generators:
    - list:
        elements:
          - env: staging
            namespace: acme-staging
            targetRevision: develop
          - env: preprod
            namespace: acme-preprod
            targetRevision: main
          - env: prod
            namespace: acme-prod
            targetRevision: main
  template:
    metadata:
      name: 'acme-api-{{env}}'
      namespace: argocd
      labels:
        app.kubernetes.io/part-of: acme
        environment: '{{env}}'
    spec:
      project: acme
      source:
        repoURL: https://gitlab.example.com/acme/acme-acme.git
        targetRevision: '{{targetRevision}}'
        path: charts/acme-api
        helm:
          valueFiles:
            - values.yaml
            - 'values-{{env}}.yaml'
      destination:
        server: https://kubernetes.default.svc
        namespace: '{{namespace}}'
      syncPolicy:
        syncOptions:
          - ApplyOutOfSyncOnly=true
```

> **Note** : la sync policy est la même pour toutes les Applications générées. Pour différencier auto-sync (staging) vs manuel (prod), utiliser des ApplicationSets séparés ou gérer la sync policy au niveau AppProject (sync windows).

## ApplicationSet avec Git Generator (app-of-apps)

Génère une Application pour chaque dossier trouvé dans un chemin Git :

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: acme-all-apps
  namespace: argocd
spec:
  generators:
    - git:
        repoURL: https://gitlab.example.com/acme/acme-acme.git
        revision: main
        directories:
          - path: charts/*
  template:
    metadata:
      name: 'acme-{{path.basename}}'
      namespace: argocd
    spec:
      project: acme
      source:
        repoURL: https://gitlab.example.com/acme/acme-acme.git
        targetRevision: main
        path: '{{path}}'
      destination:
        server: https://kubernetes.default.svc
        namespace: acme-prod
```

## ApplicationSet avec Matrix Generator

Combine deux generators pour produire le produit cartésien (ex: apps x environnements) :

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: acme-matrix
  namespace: argocd
spec:
  generators:
    - matrix:
        generators:
          - git:
              repoURL: https://gitlab.example.com/acme/acme-acme.git
              revision: main
              directories:
                - path: charts/*
          - list:
              elements:
                - env: staging
                  namespace: acme-staging
                  targetRevision: develop
                - env: prod
                  namespace: acme-prod
                  targetRevision: main
  template:
    metadata:
      name: '{{path.basename}}-{{env}}'
      namespace: argocd
    spec:
      project: acme
      source:
        repoURL: https://gitlab.example.com/acme/acme-acme.git
        targetRevision: '{{targetRevision}}'
        path: '{{path}}'
        helm:
          valueFiles:
            - values.yaml
            - 'values-{{env}}.yaml'
      destination:
        server: https://kubernetes.default.svc
        namespace: '{{namespace}}'
```

## Règles

- **List generator** — quand les environnements sont fixes et connus d'avance (cas le plus courant)
- **Git generator** — quand les applications sont découvertes dynamiquement depuis la structure du repo (app-of-apps)
- **Matrix generator** — quand on veut le produit cartésien de deux dimensions (apps x envs)
- **Cluster generator** — pas utilisé dans notre setup (cluster unique a managed Kubernetes platform)
- Toujours définir les **labels** dans le template pour le filtrage et le monitoring
- Les ApplicationSets sont **gérés centralement** — pas de modification manuelle des Applications générées

# Patterns — Application ArgoCD

## Application simple (Helm + valeurs par environnement)

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: acme-api-staging
  namespace: argocd
  labels:
    app.kubernetes.io/part-of: acme
    environment: staging
  finalizers:
    - resources-finalizer.argocd.argoproj.io
spec:
  project: acme
  source:
    repoURL: https://gitlab.example.com/acme/acme-acme.git
    targetRevision: develop
    path: charts/acme-api
    helm:
      valueFiles:
        - values.yaml
        - values-staging.yaml
  destination:
    server: https://kubernetes.default.svc
    namespace: acme-staging
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
      - CreateNamespace=true
      - ApplyOutOfSyncOnly=true
    retry:
      limit: 5
      backoff:
        duration: 5s
        factor: 2
        maxDuration: 3m
```

## Application production (sync manuel)

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: acme-api-prod
  namespace: argocd
  labels:
    app.kubernetes.io/part-of: acme
    environment: prod
  annotations:
    notifications.argoproj.io/subscribe.on-sync-succeeded.slack: acme-deployments
  finalizers:
    - resources-finalizer.argocd.argoproj.io
spec:
  project: acme
  source:
    repoURL: https://gitlab.example.com/acme/acme-acme.git
    targetRevision: main
    path: charts/acme-api
    helm:
      valueFiles:
        - values.yaml
        - values-prod.yaml
  destination:
    server: https://kubernetes.default.svc
    namespace: acme-prod
  syncPolicy:
    syncOptions:
      - CreateNamespace=false
      - ApplyOutOfSyncOnly=true
    retry:
      limit: 3
      backoff:
        duration: 5s
        factor: 2
        maxDuration: 3m
  # Pas de syncPolicy.automated → sync manuel obligatoire
```

## Règles

- **`finalizers`** — toujours inclure `resources-finalizer.argocd.argoproj.io` pour le cleanup automatique des ressources K8s quand l'Application est supprimée
- **`targetRevision`** — `develop` pour staging, `main` pour preprod/prod, ou un tag spécifique
- **`ApplyOutOfSyncOnly`** — réduit le temps de sync en ne touchant que les ressources modifiées
- **`CreateNamespace`** — `true` pour staging (namespace créé automatiquement), `false` pour prod (namespace pré-existant)
- **`retry`** — toujours configurer pour gérer les erreurs transitoires (API server busy, webhook timeout)
- **Notifications** — utiliser `argocd-notifications` pour alerter sur les sync (Slack, Teams, email)

## Sync Waves (ordonnancement des déploiements)

Utiliser les annotations ArgoCD pour ordonner les ressources (ex: migrations avant app) :

```yaml
# La migration s'exécute en premier (wave -1)
metadata:
  annotations:
    argocd.argoproj.io/sync-wave: "-1"

# L'application se déploie ensuite (wave 0, défaut)
metadata:
  annotations:
    argocd.argoproj.io/sync-wave: "0"
```

> **Note** : les sync waves ArgoCD remplacent les Helm hooks (`helm.sh/hook: pre-upgrade`). Préférer les sync waves quand ArgoCD gère le déploiement.

## Resource Hooks

Pour exécuter des actions avant/après la sync :

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: acme-api-migration
  annotations:
    argocd.argoproj.io/hook: PreSync
    argocd.argoproj.io/hook-delete-policy: HookSucceeded
spec:
  template:
    spec:
      containers:
        - name: migrate
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
          command: ["dotnet", "Referentials.Migrator.dll"]
      restartPolicy: Never
```

Hooks disponibles : `PreSync`, `Sync`, `PostSync`, `SyncFail`.

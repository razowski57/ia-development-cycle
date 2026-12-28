# Conventions ArgoCD réelles — Acme-Platform

> Extraites du dépôt `Acme-Platform` (socle private cloud a managed Kubernetes platform/the K8s distribution, GitOps
> Layer 1). Ce sont les patterns **réellement en production** — ils précisent (et
> parfois corrigent) les patterns génériques des autres `references/`. Source de
> vérité des environnements : `environments.yaml` à la racine du dépôt.

## 1. Le modèle d'environnement pilote tout (single source of truth)

`environments.yaml` est la **liste canonique unique** consommée à la fois par le
Layer 0 (Helmfile → PKI/DNS) et le Layer 1 (générateurs ApplicationSet). Aucune
liste d'env dupliquée ailleurs (anti-dérive — ADR-010).

```yaml
environments:
  - name: dev          # outils de socle, apex *.example.com
    subdomain: example.com
    federation: broker
    ingressClass: traefik
    vip: 203.0.113.21
    enabled: true
    destinationCluster: in-cluster
  - name: test         # namespaces applicatifs PROJECT
    subdomain: test.project.example.com
    federation: broker
    ingressClass: traefik-test
    vip: 203.0.113.23
    enabled: true
    destinationCluster: in-cluster
  - name: integration  # …
  - name: preprod      # federation: adfs, enabled: false
  - name: prod         # federation: adfs, enabled: false, subdomain sans préfixe
```

Règles tirées de ce fichier :

- **`enabled: false` ⇒ AUCUNE ressource créée** pour l'env. preprod/prod restent
  désactivés tant que l'offre commerciale n'est pas signée. On **n'ajoute pas** un
  env au générateur tant qu'il n'est pas `enabled`.
- **`destinationCluster`** rend le déploiement *cluster-agnostic* : `in-cluster`
  (co-localisé) ou URL d'un cluster dédié — **sans toucher aux manifests**, seul le
  routage ArgoCD change.
- **`federation`** : `broker` (non-prod) → `adfs` (preprod/prod). Porté par env.
- **Une VIP MetalLB + une IngressClass `traefik-<env>` par env** : isolation de
  blast radius (DDoS/pentest cloisonnés).

> **Anti-pattern banni (ADR-010)** : *branches Git par environnement* = dérive de
> config. On reste sur **overlays / valeurs par env dans une seule branche**.

## 2. Sync policy : automated + selfHeal PARTOUT — le gating est dans Git

Contrairement au tableau « staging=Auto / prod=Manuel » souvent supposé, le dépôt
réel utilise **la même sync policy automatisée sur toutes les Applications**
(plateforme ET tenants) :

```yaml
syncPolicy:
  automated:
    prune: true        # supprime les ressources retirées du Git
    selfHeal: true     # réverte toute dérive manuelle du cluster
  syncOptions:
    - CreateNamespace=true     # quand l'Application crée son ns
    - ServerSideApply=true     # gros manifests / CRDs (évite la limite annotation 256 ko)
```

Le **contrôle d'accès à un environnement ne passe pas par un `sync: manual`** mais
par :

1. le flag **`enabled`** d'`environments.yaml` (un env non-`enabled` n'est pas
   généré du tout) ;
2. la **PR sur `main`** (revue + gates CI) : promouvoir = merger un commit.
   ArgoCD tire ensuite automatiquement.

> Pour un prod régulé exigeant un geste humain *dans ArgoCD*, on retirerait
> `automated` sur la seule Application prod (sync manuelle / sync windows au niveau
> AppProject). Ce n'est **pas** le choix de Acme : la barrière est la PR Git.

`ServerSideApply=true` est mis sur les Applications portant des CRD volumineuses ou
des charts upstream lourds (external-secrets, linkerd, vault, keycloak, traefik).

## 3. Ordonnancement par sync-waves (et non par dépendances implicites)

L'ordre de convergence est **explicite** via `argocd.argoproj.io/sync-wave` (annoté
sur chaque Application). Cartographie réelle :

| Wave | Contenu | Exemples réels |
|------|---------|----------------|
| **0** | CRDs, opérateurs de base, ConfigMaps socle | `external-secrets`, `linkerd-crds`, `trust-manager`, `*-config` |
| **1** | Opérateurs + stores + briques 2nd niveau | `cnpg-operator`, `keycloak-operator`, `cluster-secret-store`, `loki`/`mimir`/`tempo`, `nexus`, `trust-bundle`, `linkerd-identity` |
| **2** | CR applicatifs consommant les CRDs/stores | `keycloak`, `linkerd-control-plane`, `grafana`, `alloy`, `registry-node-config` |
| **3** | Ingress per-env (a besoin du mesh wave 2 + middlewares wave 0) | `appset-traefik` (test/integration) |
| **4** | Post-déploiement (a besoin du CR up) | `keycloak-users` (import de realm) |

Règle : **CRD en wave 0, opérateur en wave 1, CR applicatif en wave 2+**. Une
ApplicationSet qui dépend d'autres briques porte sa wave dans le `template.metadata`.

## 4. App-of-apps : root.yaml + recurse

Point d'entrée unique du Layer 1, enregistré **une fois** après le bootstrap :

```yaml
kind: Application
metadata:
  name: platform
  namespace: argocd
  finalizers:
    - resources-finalizer.argocd.argoproj.io   # supprime les ressources enfant si l'app est supprimée
spec:
  project: platform
  source:
    repoURL: https://gitlab.example.com/acme/platform.git
    targetRevision: main
    path: platform/applications
    directory:
      recurse: true        # découvre toutes les Applications/ApplicationSets du dossier
  destination:
    server: https://kubernetes.default.svc
    namespace: argocd
  syncPolicy:
    automated: { prune: true, selfHeal: true }
    syncOptions: [CreateNamespace=true]
```

Convention de dossiers :

```
platform/
├── argocd/          # AppProjects + root.yaml — appliqués HORS-BANDE (pas par le root app)
│   ├── project-*.yaml
│   └── root.yaml
├── applications/    # Applications + ApplicationSets — synchronisés PAR le root app
│   ├── <composant>.yaml
│   └── appset-<feature>.yaml
└── components/      # charts/kustomize/YAML bruts consommés par les applications
```

## 5. Un AppProject par blast-radius (moindre privilège)

Plutôt qu'un seul projet « tout le cluster », Acme segmente par périmètre de
privilège. Projets réels : `platform`, `platform-operators`, `platform-trust`
(seul autorisé à cibler `cert-manager`), `platform-node`, `mesh`, `observability`,
`tenants`, `tenant-keycloak`, `tenant-vaults`.

Règles de durcissement systématiques :

- **`sourceRepos` énumérés** (jamais `'*'`) : le repo GitLab du projet + les Helm
  repos upstream réellement utilisés.
- **`clusterResourceWhitelist` / `namespaceResourceWhitelist` énumérés par `kind`**
  (jamais de wildcard) : un projet « applicatif » n'a pas le droit de créer des
  `ClusterRole`/CRD ; ceux-ci vivent dans les projets opérateurs dédiés.
- **`destinations` bornées** à la liste des namespaces du projet.

### Projet tenant — borné à `project-*` (guardrail multi-tenant)

```yaml
kind: AppProject
metadata: { name: tenants, namespace: argocd }
spec:
  sourceRepos: [https://gitlab.example.com/acme/platform.git]
  destinations:
    - server: https://kubernetes.default.svc
      namespace: 'project-*'          # un tenant ne peut viser QUE ses namespaces
  clusterResourceWhitelist:
    - { group: '', kind: Namespace }   # seule ressource cluster autorisée
  namespaceResourceWhitelist:          # uniquement les guardrails, PAS de workloads
    - { group: '', kind: ResourceQuota }
    - { group: '', kind: LimitRange }
    - { group: networking.k8s.io, kind: NetworkPolicy }
    - { group: rbac.authorization.k8s.io, kind: Role }
    - { group: rbac.authorization.k8s.io, kind: RoleBinding }
    - { group: external-secrets.io, kind: ExternalSecret }
```

## 6. Choix du générateur ApplicationSet selon le cas réel

| Besoin réel | Générateur | Exemple Acme |
|-------------|-----------|---------------|
| Ingress **par env** (liste figée d'env `enabled`) | **list** | `appset-traefik` : projection d'`environments.yaml`, ne contient QUE test/integration (dev en L0, preprod/prod désactivés) |
| 1 ressource **par overlay tenant** découvert | **git directories** (`tenants/overlays/project-*`) | `appset-tenants` (ns + quotas + netpol + rbac) |
| Lire des **métadonnées par tenant** (federation, tier) | **git files** (`project-*/env.yaml`) | `appset-tenant-keycloak` — `federation: '{{ dig "federation" "broker" . }}'` |
| Chart upstream + extras locaux par tenant | **multi-source** (`sources:`) | `appset-tenant-vaults` (chart Vault upstream + Certificate/NetworkPolicy locaux) |

Détails du générateur **list** per-env (verbatim) :

```yaml
spec:
  goTemplate: true
  goTemplateOptions: ["missingkey=error"]   # échoue si une clé manque (cohérence)
  generators:
    - list:
        elements:                            # projection des env `enabled` SEULEMENT
          - { env: test,        namespace: traefik-test,        ingressClass: traefik-test,        vip: 203.0.113.23 }
          - { env: integration, namespace: traefik-integration, ingressClass: traefik-integration, vip: 203.0.113.24 }
  template:
    metadata:
      name: 'traefik-{{.env}}'
      annotations: { argocd.argoproj.io/sync-wave: "3" }
    spec:
      source:
        helm:
          releaseName: '{{.ingressClass}}'   # nom de release stable = pas de churn au cutover
          skipCrds: true                     # CRDs traefik.io déjà fournies par the K8s distribution
          values: |
            service:
              type: LoadBalancer
              spec: { loadBalancerIP: {{.vip}} }   # VIP épinglée (policy : loadBalancerIP requis)
            providers:
              kubernetesIngress: { ingressClass: {{.ingressClass}} }
              kubernetesCRD: { allowCrossNamespace: true }   # ref. middlewares partagés du ns `traefik`
```

> **Évolution prévue (ROADMAP)** : à l'activation de preprod/prod ou au passage
> multi-cluster, migrer le générateur **list → git files** (1 fichier de métadonnées
> par env) pour ne plus éditer la liste en dur.

## 7. Pièges réels (golden cases)

- **dev n'est PAS dans l'ApplicationSet Traefik** : l'ingress du socle (classe
  `traefik`, VIP `.21`) est déployé en **Layer 0 (Helmfile)**, pas en GitOps. Sinon
  poule-œuf : ArgoCD tire `gitlab.example.com` *via cet ingress* avant que le Layer 1
  ne se synchronise. → Ce qui sert le handoff GitOps ne peut pas dépendre du GitOps.
- **Nommage `staging` vs `test`** : `staging` est un alias historique normalisé sur
  `test`. Ne pas réintroduire `staging` comme nom d'env.
- **Pas de wildcard dans un AppProject** : un `clusterResourceWhitelist: ['*']` ou un
  `sourceRepos: ['*']` casse le moindre privilège — refusé en revue.
- **`releaseName` doit rester stable** au renommage d'une Application, sinon churn
  Helm (ressources recréées) = trou de service.

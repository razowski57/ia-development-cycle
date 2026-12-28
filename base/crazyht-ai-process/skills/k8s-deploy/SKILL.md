---
name: k8s-deploy
description: Concevoir et générer des configurations Kubernetes (Helm charts, Helmfile, manifests) pour le déploiement sur K8s/a managed Kubernetes platform. Utilise ce skill quand l'utilisateur veut créer un chart Helm, configurer un déploiement K8s, organiser les values par environnement, ou diagnostiquer un problème de déploiement. Se déclenche aussi pour "Helm", "Helmfile", "K8s", "Kubernetes", "déploiement", "chart", "values", "a managed Kubernetes platform".
---

# Déploiement Kubernetes (Helm + Helmfile)

Skill de conception et génération de configurations de déploiement Kubernetes.

## Stack de déploiement

| Outil | Usage |
|-------|-------|
| **Helm** | Packaging des applications (charts) |
| **Helmfile** | Orchestration des releases multi-environnement |
| **Kubernetes** | Runtime de conteneurs |
| **a managed Kubernetes platform** | Infrastructure sous-jacente (StorageClass, PV/PVC) |
| **ArgoCD** | GitOps — synchronisation déclarative du cluster (voir skill `argocd`) |
| **External Secrets Operator** | Injection secrets depuis HashiCorp Vault |

## Structure Helm chart

```
charts/{app-name}/
├── Chart.yaml                    # Metadata du chart
├── values.yaml                   # Valeurs par défaut
├── values-staging.yaml           # Override staging
├── values-preprod.yaml           # Override preprod
├── values-prod.yaml              # Override production
├── templates/
│   ├── _helpers.tpl              # Helpers Go templates
│   ├── deployment.yaml           # Deployment K8s
│   ├── service.yaml              # Service K8s
│   ├── ingress.yaml              # Ingress (si applicable)
│   ├── configmap.yaml            # ConfigMaps
│   ├── secret.yaml               # ExternalSecret (HashiCorp Vault via ESO)
│   ├── networkpolicy.yaml        # Segmentation réseau pod-to-pod
│   ├── pdb.yaml                  # PodDisruptionBudget (disponibilité maintenance)
│   ├── serviceaccount.yaml       # ServiceAccount dédié par application
│   ├── hpa.yaml                  # Horizontal Pod Autoscaler
│   └── tests/
│       └── test-connection.yaml  # Test de connectivité
```

## Helmfile

```
helmfile/
├── helmfile.yaml                 # Releases et environnements
├── environments/
│   ├── staging.yaml              # Variables staging
│   ├── preprod.yaml              # Variables preprod
│   └── prod.yaml                 # Variables prod
```

Pour les détails (structure helmfile.yaml, workflow diff/apply, Go templates) → lire `references/helmfile-patterns.md`

## Manifests Kubernetes

### Deployment — éléments obligatoires

- `resources` (requests + limits)
- `livenessProbe` + `readinessProbe` + `startupProbe`
- `securityContext` (non-root, read-only filesystem si possible)
- Labels standardisés (`app`, `version`, `environment`)
- **Validation CI** : `helm lint` + `kubeconform` (schémas K8s) + `OPA/Conftest` (policies sécurité)
- **Frontend** : servi via nginx avec SPA fallback (`try_files $uri /index.html`)

### Health checks

| Probe | Chemin | Intervalle | Usage |
|-------|--------|-----------|-------|
| **liveness** | `/health/live` | 10s | Redémarre le pod si KO |
| **readiness** | `/health/ready` | 5s | Retire du service si KO |
| **startup** | `/health/startup` | 5s (max 30 checks) | Attend le démarrage |

### Patterns de déploiement

| Pattern | Usage | Configuration |
|---------|-------|---------------|
| **Rolling update** | Par défaut | `maxSurge: 1`, `maxUnavailable: 0` |
| **Blue/Green** | Zéro downtime critique | 2 deployments, switch de service |
| **Canary** | Déploiement progressif | Pourcentage de trafic graduel |

Pour les détails (init containers, monitoring annotations, Helm hooks migrations) → lire `references/k8s-manifest-patterns.md`

## a managed Kubernetes platform spécifique

| Ressource | Convention |
|-----------|-----------|
| StorageClass | `a managed Kubernetes platform-dynamicfile` ou `a managed Kubernetes platform-volume` |
| PersistentVolume | Provisionné dynamiquement via StorageClass |
| Contraintes | Vérifier les quotas et limites du cluster |

## Secrets et values

Pour les détails (External Secrets Operator YAML, values strategy) → lire `references/external-secrets-patterns.md`

**Canon secrets** : Vault (via External Secrets Operator) est la **seule source légitime** de
secrets — voir le canon partagé `shared-security-checklist` (section *Secrets*). Aucun secret en
clair dans `values.yaml`, `values-{env}.yaml`, les ConfigMaps, ni les manifests. Un secret en clair
committé est compromis (historique git) : on bascule sur un `ExternalSecret`, on ne « masque » pas.

## Champs immutables (delete/recreate au déploiement)

Certains champs **ne sont pas patchables** : les changer force K8s/ArgoCD à **détruire puis recréer**
la ressource. Sur une charge avec état ou un Service exposé, cela signifie downtime ou perte de
données. Avant de modifier un de ces champs, le geste doit être **intentionnel et signalé**.

| Ressource | Champ immuable | Conséquence si modifié |
|-----------|----------------|------------------------|
| Deployment | `spec.selector.matchLabels` | Apply rejeté → delete/recreate du Deployment manuel |
| StatefulSet | `spec.serviceName`, `spec.volumeClaimTemplates`, `spec.selector` | Recréation du StatefulSet — **risque de perte des volumes/données** |
| Service | `spec.clusterIP`, `spec.type` (selon transition) | Recréation du Service → nouvelle IP, coupure réseau |
| PersistentVolumeClaim | `spec.storageClassName`, `spec.resources.requests.storage` (réduction) | Apply rejeté — un PVC ne se rétrécit pas, la StorageClass est figée |
| Pod / template | `spec.nodeName` | Replanification, pod recréé |
| Job | `spec.template`, `spec.completions`, `spec.selector` | Apply rejeté — recréer le Job |

> Sous ArgoCD, un champ immuable modifié apparaît en **OutOfSync** et la sync échoue (ou recrée la
> ressource si la policy l'autorise). C'est un signal, pas un détail.

## Cohérence inter-environnements

Les values doivent rester **cohérentes** entre `dev`/`staging` ↔ `preprod` ↔ `prod` : une
divergence doit être **intentionnelle et justifiée**, jamais un oubli.

| À vérifier d'un env à l'autre | Divergence suspecte |
|-------------------------------|---------------------|
| `livenessProbe`/`readinessProbe`/`startupProbe` | Probe présente en dev mais absente en prod |
| `resources.requests`/`limits` | Limits définies en staging, absentes en prod |
| `replicas` / HPA | `replicas: 1` en prod alors que staging en a 3 |
| `image.repository`/`image.tag` | Tag pinné en staging, `latest` en prod (ou registries différents) |
| Clés de values | Une clé existe dans un env et pas dans l'autre (typo, oubli de report) |

Règle : le `helm template` rendu de **chaque** env est relu, et les écarts entre rendus sont
expliqués un par un. Un écart non expliqué est un bug.

## Red flags (signaux d'alarme — t'arrêter)

- Image en `latest` ou tag non pinné (`:main`, pas de digest) — surtout en prod.
- `resources.requests`/`limits` absents sur un conteneur.
- Un secret, token ou mot de passe **en clair** dans les values, un ConfigMap ou un manifest.
- Un **champ immutable** modifié (selector, `volumeClaimTemplates`, `clusterIP`, `storageClassName`…) sans intention explicite de recréer la ressource.
- Une probe (`liveness`/`readiness`) manquante en prod, ou divergente entre environnements.
- Une divergence de values dev↔prod non justifiée (replicas, limits, image, clé manquante).
- `securityContext` privilégié ou root, `runAsNonRoot` absent.

## Vérification (preuves exigées avant de dire « prêt »)

1. `helm template` **rendu par environnement** a été relu (staging, preprod, prod) — pas seulement les values.
2. Le **diff de rendu** entre environnements est établi et chaque écart est intentionnel et justifié.
3. La **cohérence inter-env** est confirmée : probes, limits, replicas, images présents et cohérents.
4. Aucun champ immuable n'est modifié sans geste explicite de recréation (impact downtime/données évalué).
5. Validation CI lancée (`helm lint`, `kubeconform`, `OPA/Conftest`) — sortie lue, pas supposée.
6. Aucun secret en clair (grep des motifs) ; Vault/ESO seule source.
7. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

## Conventions réelles Acme-Platform

Pour les patterns éprouvés en production (Helmfile Layer 0 `needs:` DAG,
réutilisation du provider vs recréation de ressources à champs immutables, kustomize
tenant base+overlays, NetworkPolicy default-deny additive, ESO `ClusterSecretStore`
vs `SecretStore` namespacé, cert-manager par env, VIP épinglée) → lire
`references/acme-platform-conventions.md`.

## Troubleshooting

Pour les détails (commandes de diagnostic, problèmes courants) → lire `references/k8s-troubleshooting.md`

## Output

| Élément | Détail |
|---------|--------|
| **Format** | YAML (.yaml) |
| **Emplacement** | `charts/` et `helmfile/` dans le repo cible |
| **Contenu** | Charts Helm, Helmfile, values par environnement |

## Notes

- Ce skill est auto-suffisant — la structure Helm chart est documentée directement ci-dessus
- Pour les conventions d'environnement et de sécurité, consulter le skill `devops-architecture`
- Pour les pipelines de déploiement, consulter le skill `gitlab-ci`
- Pour le GitOps et la synchronisation ArgoCD, consulter le skill `argocd`

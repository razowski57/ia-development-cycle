# Conventions Helm / Kustomize réelles — Acme-Platform

> Extraites du dépôt `Acme-Platform` (socle private cloud a managed Kubernetes platform/the K8s distribution). Patterns
> **réellement en production**. La plateforme est en **deux couches** : Layer 0
> (socle « break-glass », **Helmfile impératif**) et Layer 1 (plateforme + tenants,
> **GitOps ArgoCD déclaratif** — voir skill `argocd`).

## 1. Helmfile Layer 0 — ordre d'amorçage par `needs:` (DAG)

L'ordre de bootstrap n'est pas implicite : il est **garanti par les clés `needs:`**
(graphe de dépendances), pas par l'ordre des `releases:`.

```yaml
helmDefaults:
  wait: true
  timeout: 600
  createNamespace: true
  atomic: false        # un rollback auto masquerait l'état réel au bootstrap

environments:
  default:
    values: [environments/default.yaml]   # source de vérité du cluster
---
releases:
  - name: pki
    namespace: cert-manager
    chart: ./charts/pki
    needs:
      {{- if .Values.certManager.manage | default false }}
      - cert-manager/cert-manager        # `needs:` CONDITIONNEL (selon installed:)
      {{- end }}
    secrets: [secrets/pki.sops.yaml]      # secrets SOPS chargés par release
    values: [values/pki.yaml.gotmpl]

  - name: gitlab
    chart: ./charts/gitlab
    timeout: 1200                         # override par release (Omnibus = long startup)
    needs: [cert-manager/pki]
```

Chaîne réelle : `storageclass → cert-manager → pki → {powerdns, vault, gitlab} →
argocd → traefik-config → traefik`.

## 2. Réutiliser le provider plutôt que recréer (champs immutables)

Pattern clé pour les ressources à **champs immutables** (StorageClass `provisioner`,
PVC `accessModes/storageClassName`) : **ne pas recréer ce que le cluster fournit**.

```yaml
# environments/default.yaml
storage:
  className: a managed Kubernetes platform-volume
  manageClass: false      # ADR-008 : the K8s distribution fournit déjà la SC → on la réutilise
certManager:
  manage: false           # ADR-011 : the K8s distribution fournit déjà cert-manager → réutilisé
```

```yaml
# helmfile : la release n'est installée QUE si on doit gérer la ressource
- name: storageclass
  installed: {{ .Values.storage.manageClass | default false }}   # OFF par défaut
```

> **Règle « déclarer par nom, consommer par référence »** : recréer une StorageClass
> existante (champs immutables : `provisioner`, `parameters`) provoque une collision
> d'ownership/CRD. On référence par nom (`storageClass: a managed Kubernetes platform-volume`) partout.
> Idem PVC : `accessModes`/`storageClassName`/`resources.requests` sont **immutables**
> après création — un changement exige `kubectl delete pvc` manuel (documenté en
> runbook, **jamais** automatisé : safe-by-design).

## 3. Versions : épinglées, jamais `:latest`, idéalement par digest

```yaml
# environments/default.yaml — single source of truth des versions
versions:
  certManager: v1.20.2
  vaultChart: "0.32.0"
  argocdChart: "9.5.17"
  traefikChart: "36.2.0"
powerdns:
  image: powerdns/pdns-auth-50:5.0.5@sha256:f626764557339d0b9d…   # tag + digest
gitlab:
  image: gitlab/gitlab-ce:18.11.4-ce.0
```

Charts upstream : version épinglée au **niveau Helmfile/Application** (pas dans le
chart). Charts locaux : restent à `0.1.0` (on fait évoluer via overlays/patches, pas
par bump de version).

## 4. SecurityContext durci (le défaut, exceptions documentées)

```yaml
# Le défaut visé (ex. powerdns) :
podSecurityContext:
  runAsNonRoot: true
  runAsUser: 953
  fsGroup: 953
  seccompProfile: { type: RuntimeDefault }
securityContext:
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities:
    drop: ["ALL"]
    add: ["NET_BIND_SERVICE"]     # uniquement la capability réellement requise
```

Quand un composant **ne peut pas** être durci (GitLab Omnibus / Nexus exigent un
rootfs inscriptible et root), on garde le minimum (`allowPrivilegeEscalation: false`
+ `seccompProfile: RuntimeDefault`) et on **documente l'exception** (EXC-XXXX +
`.trivyignore` scopé — voir skill `gitlab-ci`). **Pas de fix muet.**

## 5. Kustomize tenant : base de guardrails + overlays par tier

La plateforme **possède & fournit** les limites du tenant ; le consommateur ne les
définit jamais (contrat plateforme/tenant). Mécanisme : **une base sans namespace +
un overlay par tier** qui injecte le `namespace:` et patche les quotas.

```yaml
# tenants/base/kustomization.yaml — ressources namespacées, SANS namespace fixe
resources:
  - resourcequota.yaml          # bornes CPU/mém/PVC/pods
  - limitrange.yaml             # défauts par conteneur
  - networkpolicy-default-deny.yaml
  - networkpolicy-allow-dns.yaml
  - networkpolicy-allow-ingress-traefik.yaml
  - rbac.yaml                   # Role developer least-privilege (secrets en RO)
```

```yaml
# tenants/overlays/project-dev/kustomization.yaml
namespace: project-dev             # injecté → s'applique à toute la base
resources:
  - namespace.yaml
  - ../../base
patches:
  - path: quota-patch.yaml      # override de quota propre au tier
    target: { kind: ResourceQuota, name: tenant-quota }
```

```yaml
# tenants/overlays/project-dev/namespace.yaml
kind: Namespace
metadata:
  name: project-dev                # préfixe `project-` OBLIGATOIRE (policy + AppProject)
  labels:
    example.com/tenant: project
    example.com/tier: dev
    pod-security.kubernetes.io/enforce: baseline   # PSA (durcir en `restricted`)
```

Règles tirées du RBAC baseline : un overlay tenant ne peut **jamais** ré-octroyer un
droit retiré (pas de bind de `ClusterRole`, pas d'écriture sur
`secrets`/`roles`/`networkpolicies`, pas de Group large type `system:authenticated`,
pas de SA cross-namespace). Ces invariants sont **gardés par des policies Conftest**
(voir skill `gitlab-ci`, golden cases FIND-006/007/008).

## 6. NetworkPolicy : default-deny puis ouvertures additives explicites

```yaml
# 1) Tout fermé (ingress + egress)
kind: NetworkPolicy
metadata: { name: default-deny }
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
---
# 2) DNS egress (ciblé par label, pas namespace: '*')
spec:
  podSelector: {}
  policyTypes: [Egress]
  egress:
    - to:
        - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: kube-system } }
          podSelector: { matchLabels: { k8s-app: kube-dns } }
      ports: [{ protocol: UDP, port: 53 }, { protocol: TCP, port: 53 }]
---
# 3) Ingress depuis les Traefik per-env uniquement (ns AND pod label)
spec:
  podSelector: {}
  policyTypes: [Ingress]
  ingress:
    - from:
        - namespaceSelector:
            matchExpressions:
              - { key: kubernetes.io/metadata.name, operator: In, values: [traefik, traefik-test, traefik-integration] }
          podSelector: { matchLabels: { app.kubernetes.io/name: traefik } }
```

## 7. External Secrets : ClusterSecretStore (plateforme) vs SecretStore (tenant)

Deux portées strictement séparées (invariant audité FIND-007) :

```yaml
# Tenant : SecretStore NAMESPACÉ `tenant-vault` → Vault DU namespace tenant
kind: SecretStore
metadata: { name: tenant-vault, namespace: project-dev }
spec:
  provider:
    vault:
      server: https://vault-project-dev.project-dev.svc:8200
      path: secret
      version: v2
      caProvider: { type: ConfigMap, name: acme-ext-ca, key: ca.crt }  # CA-only
      auth:
        kubernetes: { mountPath: kubernetes, role: tenant-secrets, serviceAccountRef: { name: tenant-secrets } }
---
# Bootstrap d'admin : depuis le ClusterSecretStore PLATEFORME (réservé socle)
kind: ExternalSecret
spec:
  secretStoreRef: { name: vault-platform, kind: ClusterSecretStore }
  data:
    - { secretKey: password, remoteRef: { key: platform/tenant-keycloak/project-dev, property: admin-password } }
```

> Un `ExternalSecret` d'overlay tenant **doit** viser le `SecretStore` namespacé
> `tenant-vault` (jamais le `ClusterSecretStore` plateforme, jamais cross-namespace).
> Auto-unseal Vault par tenant via moteur **Transit** du Vault plateforme
> (`key_name: autounseal-<tenant>`).

## 8. cert-manager : Certificate + ClusterIssuer par sous-domaine/env

```yaml
kind: Certificate
spec:
  secretName: vault-server-tls
  duration: 8760h        # 1 an
  renewBefore: 720h      # 30 j
  privateKey: { algorithm: ECDSA, size: 256, rotationPolicy: Always }
  dnsNames: [vault, vault.vault.svc, vault.vault.svc.cluster.local, vault.example.com]
  issuerRef: { name: acme-ext-ca, kind: ClusterIssuer, group: cert-manager.io }
```

- **Un ClusterIssuer PKI par env** (`acme-ext-ca` dev, `acme-test-ca`,
  `acme-integration-ca` — liste `extraIssuers` extensible).
- **Sélection d'issuer explicite** (`issuerRef`/`cert-manager.io/cluster-issuer`) —
  jamais d'auto-sélection par domaine, jamais d'Issuer namespacé par défaut (modèle
  multi-cluster).

## 9. Ingress : `ingressClassName: traefik` + middlewares partagés + VIP épinglée

```yaml
# Service LoadBalancer : VIP MetalLB épinglée (policy : loadBalancerIP requis)
kind: Service
spec:
  type: LoadBalancer
  loadBalancerIP: 203.0.113.22       # VIP stable (invariant DR / DNS PowerDNS)
  externalTrafficPolicy: Local
```

Pour les routes socle, IngressRoute Traefik avec middlewares cross-namespace
(`internal-allowlist`, `security-headers` du ns `traefik`) + `ServersTransport`
(validation du cert backend en mTLS edge→backend). Tout Ingress porte
`ingressClassName: traefik` ou `traefik-<env>`.

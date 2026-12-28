# Gouvernance des gates sécurité — conventions Acme-Platform

> Extraites du pipeline réel de `Acme-Platform`. Le dépôt utilise **GitHub Actions**,
> mais la **philosophie des gates** se transpose directement en GitLab CI (stages
> `security` + `manifests`). On documente ici le *quoi/pourquoi* — porter le *comment*
> dans un `.gitlab-ci.yml` est mécanique.

## 1. Le pipeline réel (DAG de jobs, gates bloquants)

| Job | Vérifie | Bloquant |
|-----|---------|----------|
| `static` | yamllint, shellcheck, **secrets SOPS chiffrés** | ✅ |
| `charts` | `helm lint` + `helm template` + `kubeconform` (charts locaux) | ✅ |
| `manifests` | `kubeconform` (`platform/`) + `kustomize build` overlays tenants | ✅ |
| `helmfile` | rendu complet + **rendus upstream** (artefact `rendered-upstream/`) | ✅ |
| `security` *(needs: helmfile)* | Trivy + Conftest (manifests **et** upstream) + policies tenants | ✅ |
| `precommit` | `pre-commit run --all-files` (parité hooks locaux/CI) | ✅ |

`static`/`charts`/`manifests`/`precommit` tournent en parallèle ; `security`
**dépend** de `helmfile` (il consomme l'artefact des rendus upstream).
Transposition GitLab CI : `needs: [helmfile]` sur le job `security`.

## 2. Render-then-scan : scanner le RENDU, pas les templates

Principe central : on **rend** charts/kustomize/helmfile en YAML K8s concret, puis on
scanne le **rendu**. Un template Helm non rendu ne reflète pas ce qui sera déployé.

Deux surfaces, séparées pour scoper les exceptions :

- **`rendered/`** — nos manifests : charts locaux (1 fichier par chart), overlays
  tenants (`kustomize build` → `rendered/tenant-<name>.yaml`), manifests GitOps bruts
  (`platform/applications`, `platform/argocd`, `tenants/argocd`).
- **`rendered-upstream/`** — dépendances upstream rendues (cert-manager, vault,
  argocd), 1 fichier par release.

> Détail réel : cert-manager est `installed: false` par défaut (réutilisé du provider).
> Le job le rend quand même avec `--state-values-set certManager.manage=true` pour
> **scanner le scénario réellement déployable**, pas une version tronquée.

## 3. Gate « périmètre complet » — pas de vert sur surface tronquée (FIND-002)

Avant de scanner, le job **assert que toutes les surfaces attendues existent**. Un
rendu manquant = **échec**, jamais un vert silencieux.

```bash
# Golden case FIND-002 : un render manquant doit FAIRE ÉCHOUER le gate
test -s rendered-upstream/upstream-cert-manager.yaml || exit 1
test -s rendered-upstream/upstream-vault.yaml        || exit 1
test -d rendered/platform/applications               || exit 1
test -d rendered/tenants-argocd                       || exit 1
ls rendered/tenant-*.yaml >/dev/null 2>&1            || exit 1
```

## 4. Trivy — bloquant HIGH + CRITICAL (misconfig + secret)

```bash
# Misconfig K8s sur le rendu
trivy config --severity HIGH,CRITICAL --exit-code 1 \
  --ignorefile security/.trivyignore.yaml rendered/

# Secrets sur le FS (exclut les rendus et les fichiers d'exemple)
trivy fs --scanners secret --severity HIGH,CRITICAL --exit-code 1 \
  --ignorefile security/.trivyignore.yaml \
  --skip-dirs rendered --skip-dirs rendered-upstream \
  --skip-files "bootstrap/secrets/*.example" .
```

`--exit-code 1` = gate bloquant. MEDIUM/LOW ne bloquent pas (mais restent visibles).

## 5. Conftest/OPA — policies maison bloquantes (plateforme + tenant strict)

```bash
conftest test  --policy security/policies        rendered/ rendered-upstream/
conftest verify --policy security/policies-tenant            # unit tests *_test.rego
conftest test  --policy security/policies-tenant rendered/tenant-*.yaml rendered/tenants-argocd/*.yaml
```

Policies plateforme (toute violation bloque) :

| Policy | Règle |
|--------|-------|
| `images.rego` | pas d'image `:latest` ni sans tag/digest (containers **et** initContainers) |
| `ingress.rego` | `ingressClassName` ∈ `^traefik(-(test\|integration\|preprod\|prod))?$` |
| `services.rego` | `Service` LoadBalancer → `loadBalancerIP` obligatoire (VIP stable) |
| `namespaces.rego` | namespace labellisé tenant → préfixe `project-` obligatoire |

Policies tenant strict (defense-in-depth, golden cases d'audits réels) :

| Policy | Incident | Règle |
|--------|----------|-------|
| `namespaces.rego` | FIND-001 | **tout** Namespace d'overlay préfixé `project-` (même sans label) |
| `rbac.rego` | FIND-006 | pas de bind `ClusterRole`, pas d'écriture sur ressources sensibles, pas de Group large, pas de SA cross-namespace |
| `externalsecret.rego` | FIND-007 | `ExternalSecret` → uniquement `SecretStore` `tenant-vault` namespacé |
| `argocd-project.rego` | FIND-008 | `AppProject`/`ApplicationSet` tenant bornés `project-*`, générateur git only, chemins `tenants/overlays/project-*` |

## 6. `.trivyignore.yaml` gouverné — aucun ignore muet

Toute exception DOIT porter `id`, `paths` (scope), `statement` (résumé + pointeur EXC)
et **un fichier de décision** `security/exceptions/EXC-XXXX-*.md`. Un script CI refuse
le reste (golden case FIND-003).

```yaml
misconfigurations:
  - id: AVD-KSV-0014
    paths: ["**/gitlab.yaml"]      # scopé : ne masque pas le check ailleurs
    statement: "GitLab Omnibus exige un rootfs inscriptible — security/exceptions/EXC-0001-gitlab-omnibus-root.md"
```

```bash
# Gate gouvernance (refuse id/paths/statement manquant ou EXC inexistant)
python3 security/scripts/validate_trivyignore.py
```

Fichier de décision — sections **obligatoires** : `Constat`, `Pourquoi c'est accepté`,
`Solutions écartées`, `Conséquences / risques résiduels`, `Réévaluation`. On **corrige
par défaut** ; l'exception n'est admise que si le fix est impossible/non souhaitable.

## 7. Gate « secrets SOPS chiffrés » (job `static`)

`.gitignore` autorise `*.sops.yaml` par nom mais ne vérifie pas le **contenu**. Un
script vérifie que chaque `*.sops.yaml` suivi contient bien la métadonnée `sops:` +
les marqueurs `ENC[` (sinon : secret en clair committé → échec).

```bash
python3 security/scripts/validate_secrets_encrypted.py
```

## 8. Intégrité de l'outillage (supply-chain, FIND-005)

Tous les binaires de gate (kubeconform, helmfile, sops, helm-secrets, trivy, conftest)
sont **épinglés à une version exacte + checksum SHA256 vérifié avant extraction**.
Jamais de `latest` pour un outil qui décide d'un merge. Transposition GitLab CI :
images de job taguées par digest, `sha256sum -c` sur les binaires téléchargés.

## 9. Parité hooks pre-commit / CI

Les hooks locaux (yamllint, shellcheck, hygiène EOL, gouvernance `.trivyignore`,
SOPS) sont **rejoués en CI** (`pre-commit run --all-files`) → garantis même sans
installation locale. Le lourd (render Helm/kustomize, Trivy, Conftest) reste en CI.

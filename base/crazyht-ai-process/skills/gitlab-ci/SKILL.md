---
name: gitlab-ci
description: Concevoir et générer des pipelines GitLab CI/CD (.gitlab-ci.yml) conformes aux conventions du projet. Utilise ce skill quand l'utilisateur veut créer un pipeline, ajouter un job, configurer le CI/CD, ou optimiser un .gitlab-ci.yml existant. Se déclenche aussi pour "pipeline", ".gitlab-ci.yml", "CI/CD", "job GitLab", "deploy stage".
---

# GitLab CI/CD

Skill de conception et génération de pipelines GitLab CI.

## Stages standard

```yaml
stages:
  - build
  - test
  - security
  - publish
  - deploy
```

## Organisation des fichiers

```
repo-root/
├── .gitlab-ci.yml                  # Pipeline principal (includes) — à la RACINE du repo
└── .gitlab/
    └── ci/
        ├── templates/
        │   ├── .dotnet-build.yml   # Template build .NET
        │   ├── .dotnet-test.yml    # Template test .NET
        │   ├── .react-build.yml    # Template build React
        │   ├── .docker-build.yml   # Template build Docker
        │   └── .helm-deploy.yml    # Template deploy Helm
        └── jobs/
            ├── api.yml             # Jobs spécifiques à l'API
            ├── frontend.yml        # Jobs spécifiques au frontend
            └── migrations.yml      # Jobs de migration DB
```

## Conventions de nommage

| Pattern | Exemple | Stage |
|---------|---------|-------|
| `build-{target}` | `build-api`, `build-frontend` | build |
| `test-{target}` | `test-api`, `test-frontend` | test |
| `publish-{target}` | `publish-api-image` | publish |
| `deploy-{env}` | `deploy-staging`, `deploy-prod` | deploy |

## Variables

| Scope | Convention | Exemple |
|-------|-----------|---------|
| Project | `UPPER_SNAKE_CASE` | `DOCKER_REGISTRY`, `K8S_NAMESPACE` |
| Job-local | `UPPER_SNAKE_CASE` | `DOTNET_VERSION` |
| Secrets | `masked` + `protected` | `DB_PASSWORD`, `API_KEY` |

## Cache et artefacts

| Type | Usage | Clé |
|------|-------|-----|
| Cache NuGet | Packages .NET | `$CI_COMMIT_REF_SLUG-nuget` |
| Cache npm | node_modules | `$CI_COMMIT_REF_SLUG-npm` |
| Artefacts test | Résultats + coverage | Expiration 1 semaine |
| Artefacts build | Binaires publiés | Partagés entre stages |

## Rules (déclenchement)

```yaml
# Pattern monorepo : ne lancer que si les fichiers changent
rules:
  - changes:
      - src/KycCampaigns/**/*
      - Directory.Build.props
    when: always
  - when: never
```

**Robustesse des déclenchements :**

- **Bannir `only`/`except`** (legacy) — utiliser `rules:`. Les deux ne se mélangent pas dans un même job, et `only/except` n'a ni le `when` ni les `changes` fins de `rules`.
- **Ordre de `rules:if`** : la **première** règle qui matche gagne. Mettre les cas spécifiques avant les génériques ; une règle fourre-tout `- when: never` (ou `always`) en fin de liste cadre le défaut.
- **Pipelines dupliqués MR + branch** : sans `workflow:rules`, un push sur une branche avec MR ouverte lance **deux** pipelines. Cadrer au niveau projet :

```yaml
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH && $CI_OPEN_MERGE_REQUESTS
      when: never            # évite le doublon branch quand une MR est ouverte
    - if: $CI_COMMIT_BRANCH
```

- Un job **sans `rules`** tourne sur **tous** les pipelines — vérifier que c'est voulu.
- **Images de jobs pinnées** : `image: node:20.11.1` (ou digest), jamais `node:latest`. Un build non reproductible n'est pas un build.

## Secrets GitLab

| Variable | Scope | Flags | Usage |
|----------|-------|-------|-------|
| `$CI_REGISTRY_PASSWORD` | Built-in | — | Push images au registry GitLab |
| `$CI_JOB_TOKEN` | Built-in | — | Auth inter-projets GitLab |
| `$DB_PASSWORD` | Project | protected, masked | Connection string DB |
| `$VAULT_TOKEN` | Project | protected, masked | Accès HashiCorp Vault |
| `$SONAR_TOKEN` | Project | protected, masked | Auth SonarQube |

**Canon secrets** (voir `shared-security-checklist`) :

- Tout token/mot de passe est une **variable CI `masked` + `protected`**, jamais une valeur en clair dans le `.gitlab-ci.yml`. Un secret committé est compromis → on le bascule en variable, on ne le « cache » pas.
- **Pas de secret dans les logs** : ne pas `echo $TOKEN`, ne pas le passer en argument visible ; les variables `masked` sont caviardées, mais une concaténation ou un fichier dumpé fuit quand même.
- Préférer **Vault** (via `$VAULT_TOKEN` ou JWT/OIDC) pour les secrets applicatifs plutôt que des variables CI dupliquées.

## Références détaillées

Pour les détails → lire `references/pipeline-template.md` (pipeline principal, fiabilité, cache optimisé)

Pour les détails → lire `references/security-scan-jobs.md` (Trivy + SonarQube)

Pour les détails → lire `references/dag-pipeline-patterns.md` (parallélisation avec `needs:`)

Pour les détails → lire `references/template-extends-patterns.md` (templates `extends:`)

Pour les détails → lire `references/environment-deploy-patterns.md` (environnements + mapping branching/rules)

## Red flags (signaux d'alarme — t'arrêter)

- `only:`/`except:` (legacy) au lieu de `rules:`.
- Pipeline **dupliqué** MR + branch (pas de `workflow:rules` cadrant le doublon).
- Un secret/token **en clair** dans le YAML, ou une variable secrète non `masked`/`protected`.
- Un secret exposé dans les logs (`echo`, argument visible, fichier dumpé).
- Une **image de job non pinnée** (`node:latest`, `mcr.microsoft.com/...:latest`).
- Un job **sans `rules`** qui tourne sur tous les pipelines sans que ce soit voulu.
- Ordre de `rules:if` qui fait matcher une règle générique avant la spécifique.

## Vérification (preuves exigées avant de dire « prêt »)

1. **Lint CI passé** (`gitlab-ci-lint` / CI Lint de l'instance) — sortie lue, pas supposée.
2. Les `rules` **couvrent les cas attendus** : MR, branche `develop`/`main`, tags ; pas de doublon de pipeline ; défaut explicite.
3. Aucun `only`/`except` legacy résiduel.
4. **Aucun secret exposé** : pas de valeur en clair, variables sensibles `masked` + `protected`, rien de fuité en logs (grep des motifs).
5. Toutes les **images de jobs sont pinnées** (version ou digest).
6. Cache/artefacts cohérents (clés par ref, expirations, partage inter-stages voulu).
7. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

## Output

| Élément | Détail |
|---------|--------|
| **Format** | YAML (.yml) |
| **Emplacement** | `.gitlab-ci.yml` + `.gitlab/ci/` |
| **Contenu** | Pipeline complet ou templates réutilisables |

## Références détaillées

- `references/pipeline-template.md` — pipeline principal + fiabilité + cache
- `references/security-scan-jobs.md` — Trivy + SonarQube + OWASP + CycloneDX SBOM
- `references/dag-pipeline-patterns.md` — parallélisation avec `needs:`
- `references/template-extends-patterns.md` — templates avec `extends:`
- `references/environment-deploy-patterns.md` — environnements + branching→rules
- `references/quality-gates.md` — matrice bloquant/informatif + seuils SonarQube
- `references/production-promotion.md` — Phase 5 promotion sans rebuild (re-tagging 4 tags)
- `references/security-gates-governance.md` — **conventions réelles Acme** : render-then-scan, gate périmètre complet, Trivy HIGH+CRITICAL, Conftest/OPA, `.trivyignore` gouverné (EXC), gate SOPS, golden cases FIND-00x

## Notes

- Ce skill est auto-suffisant — les templates YAML sont documentés dans les fichiers `references/`
- Pour les conventions d'environnement et de branching, consulter le skill `devops-architecture`
- Aligné avec le document source `docs/source-documents/ACME-DevSecOps-Build-Process-v1.0.md`

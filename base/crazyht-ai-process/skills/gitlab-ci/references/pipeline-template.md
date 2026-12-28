# Pipeline principal, fiabilité et cache optimisé

## Pipeline principal (.gitlab-ci.yml)

```yaml
# .gitlab-ci.yml
workflow:
  rules:
    - if: $CI_MERGE_REQUEST_IID            # MR pipelines
    - if: $CI_COMMIT_BRANCH == "develop"   # staging auto-deploy
    - if: $CI_COMMIT_BRANCH == "main"      # prod pipeline
    - if: $CI_COMMIT_TAG                   # release tags

default:
  image: mcr.microsoft.com/dotnet/sdk:10.0
  tags: [docker]
  interruptible: true

stages:
  - build
  - test
  - security
  - publish
  - deploy

variables:
  DOTNET_VERSION: "10.0"
  NODE_VERSION: "22"

include:
  - local: '.gitlab/ci/templates/.dotnet-build.yml'
  - local: '.gitlab/ci/templates/.dotnet-test.yml'
  - local: '.gitlab/ci/templates/.react-build.yml'
  - local: '.gitlab/ci/templates/.docker-build.yml'
  - local: '.gitlab/ci/templates/.helm-deploy.yml'
  - local: '.gitlab/ci/templates/.security-scan.yml'
  - local: '.gitlab/ci/jobs/api.yml'
  - local: '.gitlab/ci/jobs/frontend.yml'
  - local: '.gitlab/ci/jobs/migrations.yml'
```

## Fiabilité pipeline

```yaml
# Retry sur les jobs réseau
publish-api-image:
  retry:
    max: 2
    when: [runner_system_failure, stuck_or_timeout_failure]
  timeout: 15m

# Jobs interruptibles (annulés si le pipeline est obsolète)
build-api:
  interruptible: true

# Jobs autorisés à échouer (non-bloquants)
trivy-license-scan:
  allow_failure: true
```

## Cache optimisé

```yaml
cache:
  key:
    files: [Directory.Packages.props]    # Invalide quand les packages changent
    prefix: ${CI_DEFAULT_BRANCH}-nuget   # Fallback vers le cache de la branche par défaut
  paths:
    - ~/.nuget/packages
  policy: pull-push                       # pull en MR, push sur develop/main
```

# Templates avec `extends:`

Les jobs consomment les templates via `extends:`.

## Template de base

```yaml
# Template dans .gitlab/ci/templates/.dotnet-build.yml
.dotnet-build:
  stage: build
  image: mcr.microsoft.com/dotnet/sdk:10.0
  script:
    - dotnet restore
    - dotnet build --no-restore -c Release
  cache:
    key:
      files: [Directory.Packages.props]
      prefix: nuget
    paths: [~/.nuget/packages]
    policy: pull-push
```

## Consommation dans un job

```yaml
# Consommation dans .gitlab/ci/jobs/api.yml
build-api:
  extends: .dotnet-build
  rules:
    - changes:
        - src/{Domain}/**/*
        - Directory.Build.props
```

## Règles

- Le template est préfixé par un point (`.dotnet-build`) pour ne pas créer de job visible
- Le job qui `extends:` hérite de tout (image, script, cache) et peut surcharger des clés
- Placer les templates dans `.gitlab/ci/templates/` et les jobs dans `.gitlab/ci/jobs/`

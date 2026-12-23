# Environnements GitLab et patterns de déploiement

## Jobs d'environnement

```yaml
deploy-staging:
  stage: deploy
  environment:
    name: staging
    url: https://staging.acme.example.com
  rules:
    - if: $CI_COMMIT_BRANCH == "develop"

deploy-prod:
  stage: deploy
  environment:
    name: production
    url: https://acme.example.com
  rules:
    - if: $CI_COMMIT_TAG
  when: manual
```

## Mapping branching vers rules

| Branche | Pipeline | Deploy |
|---------|----------|--------|
| `feat/*`, `fix/*` | MR pipeline (build + test + security) | -- |
| `develop` | Full pipeline | Auto vers staging |
| `main` | Full pipeline | Manuel vers preprod/prod |
| Tags `v*` | Release pipeline | Manuel vers prod (avec approval) |

# DAG pipelines avec `needs:`

Utiliser `needs:` pour paralléliser les jobs indépendants.

## Exemple monorepo API + Frontend

```yaml
build-api:
  stage: build
  needs: []  # démarre immédiatement

build-frontend:
  stage: build
  needs: []  # démarre en parallèle de build-api

test-api:
  stage: test
  needs: [build-api]  # attend seulement le build API

test-frontend:
  stage: test
  needs: [build-frontend]  # attend seulement le build frontend

publish-api-image:
  stage: publish
  needs: [test-api]

deploy-staging:
  stage: deploy
  needs: [publish-api-image, test-frontend]
```

## Règles

- `needs: []` = le job démarre dès que le pipeline est créé (pas d'attente de stage)
- `needs: [job-a]` = attend uniquement job-a, ignore les autres jobs du stage précédent
- Limiter la profondeur du DAG pour garder la lisibilité

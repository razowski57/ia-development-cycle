# Phase 5 — Promotion vers Production

Pipeline dédié sans rebuild. Durée : 2-5 minutes.

## Principe

La promotion réutilise l'image Docker validée en Staging — pas de rebuild. Seul un re-tagging est effectué.

## Déclenchement

```yaml
# Pipeline de promotion — déclenchement manuel uniquement
promote-to-production:
  stage: deploy
  rules:
    - if: $CI_PIPELINE_SOURCE == "web"
      when: manual
  variables:
    SOURCE_PIPELINE_ID: ""  # Sélectionné via dropdown GitLab UI
  environment:
    name: production
    url: https://acme.example.com
```

L'opérateur sélectionne l'image Staging à promouvoir via `SOURCE_PIPELINE_ID` dans l'UI GitLab.

## Prérequis vérifiés avant promotion

- Tests Staging passés (E2E, smoke tests)
- Pas de CVE CRITICAL non justifiée
- Release notes validées
- Documentation de déploiement disponible
- Approbation : architecte ou tech lead (Protected Environment)

## Re-tagging (4 tags)

```yaml
promote-retag:
  stage: deploy
  script:
    # Pull l'image Staging
    - docker pull $REGISTRY/acme-api:release-${VERSION}-${SOURCE_PIPELINE_ID}

    # Re-tag avec les 4 tags de production
    - docker tag $REGISTRY/acme-api:release-${VERSION}-${SOURCE_PIPELINE_ID} $REGISTRY/acme-api:v${VERSION}
    - docker tag $REGISTRY/acme-api:release-${VERSION}-${SOURCE_PIPELINE_ID} $REGISTRY/acme-api:production
    - docker tag $REGISTRY/acme-api:release-${VERSION}-${SOURCE_PIPELINE_ID} $REGISTRY/acme-api:prod-$(date +%Y%m%d)

    # Push les 3 nouveaux tags
    - docker push $REGISTRY/acme-api:v${VERSION}
    - docker push $REGISTRY/acme-api:production
    - docker push $REGISTRY/acme-api:prod-$(date +%Y%m%d)
```

## Déploiement et vérification

```yaml
deploy-production:
  stage: deploy
  needs: [promote-retag]
  script:
    - helmfile -e production apply
  environment:
    name: production

smoke-test-production:
  stage: deploy
  needs: [deploy-production]
  script:
    - curl -f https://acme.example.com/health/live
    - curl -f https://acme.example.com/health/ready
    # Tests fonctionnels critiques
    - ./scripts/smoke-test-prod.sh
```

## Scopes requis

Le pipeline de promotion nécessite les scopes : `read_registry`, `write_registry`, `read_api`.

## Comparaison des temps

| Pipeline | Durée | Contenu |
|----------|-------|---------|
| Full build (Phase 1-4) | 30-45 min | Build, tests, scan, publish, deploy |
| Promotion (Phase 5) | 2-5 min | Re-tag + deploy + smoke tests |

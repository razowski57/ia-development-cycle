# Security scanning jobs (Trivy + SonarQube + OWASP + SBOM)

## Template complet (.gitlab/ci/templates/.security-scan.yml)

```yaml
# .gitlab/ci/templates/.security-scan.yml
.trivy-base:
  image: aquasec/trivy:0.50
  stage: security
  allow_failure: true

trivy-dependency-scan:
  extends: .trivy-base
  script:
    - trivy fs --scanners vuln --severity HIGH,CRITICAL .
  rules:
    - if: $CI_MERGE_REQUEST_IID

trivy-license-scan:
  extends: .trivy-base
  script:
    - trivy fs --scanners license .
  rules:
    - if: $CI_MERGE_REQUEST_IID

trivy-container-scan:
  extends: .trivy-base
  script:
    - trivy image --severity HIGH,CRITICAL $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
  stage: publish
  needs: [publish-api-image]

sonarqube-analysis:
  stage: security
  image: sonarsource/sonar-scanner-cli:latest
  script:
    - sonar-scanner -Dsonar.projectKey=$CI_PROJECT_NAME
  rules:
    - if: $CI_MERGE_REQUEST_IID
```

## OWASP Dependency Check (5-8 min, non-bloquant)

```yaml
owasp-dependency-check:
  stage: security
  image: owasp/dependency-check:latest
  script:
    - /usr/share/dependency-check/bin/dependency-check.sh
      --project "$CI_PROJECT_NAME"
      --scan .
      --format HTML
      --out ./dependency-check-report/
  artifacts:
    paths:
      - dependency-check-report/
    expire_in: 90 days
  allow_failure: true  # Informatif — deviendra bloquant pour CRITICAL (phase 2)
  rules:
    - if: $CI_MERGE_REQUEST_IID
```

Scanne les dépendances NuGet et npm contre la base NVD. Génère un rapport HTML archivé comme artefact GitLab.

## CycloneDX SBOM (1-2 min, non-bloquant)

```yaml
generate-sbom:
  stage: security
  image: mcr.microsoft.com/dotnet/sdk:10.0
  script:
    # Générer les SBOMs par outil natif
    - dotnet CycloneDX . -o ./sbom/ -f sbom-backend.json -j
    - npx @cyclonedx/cyclonedx-npm --output-file ./sbom/sbom-frontend.json
    # Merger les SBOMs
    - dotnet tool install --global CycloneDX.Cli
    - cyclonedx-cli merge
      --input-files ./sbom/sbom-backend.json ./sbom/sbom-frontend.json
      --output-file sbom.json
      --output-format json
  artifacts:
    paths:
      - sbom.json
    expire_in: 1 year  # Conformité réglementaire CAA
  allow_failure: true
  rules:
    - if: $CI_MERGE_REQUEST_IID
```

Génère un SBOM (Software Bill of Materials) au format CycloneDX JSON incluant toutes les dépendances backend et frontend avec transitives.

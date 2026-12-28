# Quality Gates — bloquants vs informatifs

## Quality Gates bloquants

| Phase | Contrôle | Outil | Critère |
|-------|----------|-------|---------|
| Build Backend | Format du code | `dotnet format` | 0 violation |
| Build Backend | Analyseurs Roslyn | Code Analyzers | 0 erreur |
| Build Backend | Quality Gate | SonarQube | Voir seuils ci-dessous |
| Build Backend | Tests unitaires | xUnit | 100% passent |
| Build Frontend | Lint | ESLint | 0 erreur |
| Build Frontend | Format | Prettier | 0 violation |
| Build Frontend | Quality Gate | SonarQube | Voir seuils ci-dessous |
| Build Frontend | Tests unitaires | Vitest | 100% passent |
| Build Infra | Lint Helm | `helm lint` | 0 erreur |
| Build Infra | Validation K8s | Kubeconform | Manifests valides |
| Build Infra | Policies | OPA/Conftest | Pas de conteneur privilégié, limits obligatoires |
| Tests | Tests E2E | Playwright | 100% passent |
| Publication | Push Docker | Registry | Succès (retry 3x) |
| Déploiement | Health checks | K8s probes | Pods healthy (rollback auto sinon) |
| Déploiement | Smoke tests | Custom | Endpoints critiques répondent |
| Promotion prod | Approval | GitLab Protected Env | Architecte ou tech lead |

### Seuils SonarQube (bloquants)

- 0 bug de sévérité BLOCKER ou CRITICAL
- 0 code smell CRITICAL
- 0 security hotspot non reviewé
- Conformité aux coding standards

## Contrôles informatifs (non-bloquants)

| Contrôle | Outil | Output |
|----------|-------|--------|
| Code coverage backend | dotnet-coverage | Rapport Cobertura |
| Code coverage frontend | Vitest --coverage | Rapport HTML |
| Dependency vulnerabilities | OWASP Dependency Check | Rapport HTML |
| Container vulnerabilities | Trivy | Rapport JSON |
| SBOM | CycloneDX CLI | `sbom.json` |

> **Évolution prévue** : les scans de sécurité deviendront progressivement bloquants pour les CVEs CRITICAL (phase 2, 3-6 mois).

## Stratégie de gestion des échecs

| Phase | Action en cas d'échec |
|-------|----------------------|
| Phase 1 (Build) | Stop immédiat, notification devs + tech leads, code non-mergeable |
| Phase 2 (Tests) | Stop avant publication, pas d'image poussée, investigation requise |
| Phase 3 (Publication) | Retry automatique (3 tentatives), ticket JIRA si persistant |
| Phase 4 (Déploiement) | Rollback automatique sur échec health check, notification Slack/Teams |
| Phase 5 (Promotion) | Investigation, pas de promotion, communication aux équipes |

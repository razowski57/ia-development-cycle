# Kubernetes Manifest Patterns

## Validation des manifests (CI)

### Kubeconform

Valide les manifests Helm rendus contre les schémas API Kubernetes officiels :

```bash
helm template . | kubeconform -strict -kubernetes-version 1.29.0
```

Bloquant en CI — les manifests invalides empêchent le merge.

### OPA/Conftest

Valide les policies de sécurité sur les manifests rendus :

```bash
helm template . | conftest test - --policy policies/
```

Exemples de policies :

```rego
# policies/no-privileged.rego
deny[msg] {
  input.kind == "Deployment"
  container := input.spec.template.spec.containers[_]
  container.securityContext.privileged == true
  msg := sprintf("Container %s must not be privileged", [container.name])
}

# policies/resource-limits.rego
deny[msg] {
  input.kind == "Deployment"
  container := input.spec.template.spec.containers[_]
  not container.resources.limits
  msg := sprintf("Container %s must have resource limits", [container.name])
}
```

Bloquant en CI — pas de conteneur privilégié, resource limits obligatoires.

## Init containers

Pattern pour les migrations DB ou l'attente de dépendances :

```yaml
initContainers:
  - name: run-migrations
    image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
    command: ["dotnet", "{Domain}.Migrator.dll"]
    envFrom:
      - secretRef:
          name: {{ include "{app}.fullname" . }}-db
```

## Monitoring annotations

Ajouter les annotations Prometheus sur les pods pour le scraping :

```yaml
# Dans deployment.yaml
spec:
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8080"
        prometheus.io/path: "/metrics"
```

## Helm hooks pour migrations

```yaml
# templates/migration-job.yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: {{ include "{app}.fullname" . }}-migration
  annotations:
    "helm.sh/hook": pre-upgrade
    "helm.sh/hook-weight": "-5"
    "helm.sh/hook-delete-policy": hook-succeeded
```

# Helmfile Patterns

## Structure helmfile.yaml

```yaml
environments:
  staging:
    values:
      - environments/staging.yaml
  preprod:
    values:
      - environments/preprod.yaml
  prod:
    values:
      - environments/prod.yaml

releases:
  - name: {app-name}-api
    namespace: {{ .Values.namespace }}
    chart: ./charts/{app-name}
    values:
      - charts/{app-name}/values.yaml
      - charts/{app-name}/values-{{ .Environment.Name }}.yaml
```

## Helmfile workflow

Toujours `diff` avant `apply` :

```bash
# Vérifier les changements avant de les appliquer
helmfile -e staging diff

# Appliquer après validation
helmfile -e staging apply
```

## Go templates

> **Attention** : `helmfile.yaml` utilise la syntaxe Go templates (`{{ .Values }}`, `{{ .Environment.Name }}`). Ne pas confondre avec les templates Helm qui utilisent la même syntaxe mais sont évalués dans un contexte différent.

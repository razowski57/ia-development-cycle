# External Secrets Operator Patterns

## ExternalSecret manifest

```yaml
# templates/external-secret.yaml
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
  name: {{ include "{app}.fullname" . }}-secrets
spec:
  refreshInterval: 1h
  secretStoreRef:
    name: vault-backend
    kind: ClusterSecretStore
  target:
    name: {{ include "{app}.fullname" . }}-secrets
  data:
    - secretKey: DB_PASSWORD
      remoteRef:
        key: secret/data/{{ .Values.environment }}/{app}
        property: db-password
```

## Values strategy

| Source | Usage | Priorité |
|--------|-------|----------|
| `values.yaml` | Valeurs par défaut du chart | Base |
| `values-{env}.yaml` (dans le chart) | Overrides spécifiques au chart par env | Chart-level |
| `environments/{env}.yaml` (Helmfile) | Overrides cross-releases par env | Environment-level (priorité haute) |

Règle : les valeurs communes au chart vont dans `values-{env}.yaml`. Les valeurs qui varient par release ou dépendent de l'infrastructure vont dans `environments/{env}.yaml`.

## Alternatives d'injection Vault

En plus d'External Secrets Operator, deux mécanismes alternatifs sont disponibles :

| Mécanisme | Usage | Quand l'utiliser |
|-----------|-------|------------------|
| **External Secrets Operator (ESO)** | CRD ExternalSecret → K8s Secret | Par défaut — recommandé |
| **Vault Agent Injector** | Sidecar qui injecte les secrets dans le pod | Si ESO pas disponible |
| **Vault CSI Driver** | Volume monté avec les secrets | Pour les certificats / fichiers |

### Infrastructure Vault

- HashiCorp Vault hébergé dans le **ACME Private Cloud**
- Authentification via **Kubernetes Service Accounts** (auth method kubernetes)
- **Vault audit logs** activés pour la traçabilité des accès
- **Politiques strictes** par environnement et par application
- Rotation des secrets critiques (credentials DB, API keys)

# Kubernetes Troubleshooting

## Commandes de diagnostic

```bash
# Status des pods
kubectl get pods -n {namespace} -l app={app-name}

# Logs d'un pod
kubectl logs -f -n {namespace} {pod-name}

# Events du namespace
kubectl get events -n {namespace} --sort-by=.lastTimestamp

# Décrire un pod en erreur
kubectl describe pod -n {namespace} {pod-name}

# Exec dans un pod
kubectl exec -it -n {namespace} {pod-name} -- /bin/sh
```

## Problèmes courants

| Symptôme | Cause probable | Solution |
|----------|---------------|----------|
| `CrashLoopBackOff` | Erreur au démarrage | Vérifier les logs, les variables d'env |
| `ImagePullBackOff` | Image non trouvée | Vérifier le registry, le tag, les credentials |
| `Pending` | Ressources insuffisantes | Vérifier les requests/limits et les quotas |
| `OOMKilled` | Mémoire insuffisante | Augmenter les limits mémoire |

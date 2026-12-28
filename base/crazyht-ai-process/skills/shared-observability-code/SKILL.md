---
name: shared-observability-code
description: Canon d'observabilité applicatif (.NET 10, OpenTelemetry/Aspire via Commons.ServiceDefaults, EF Core, RabbitMQ) — logs structurés, traces, métriques, health checks, identifiant de corrélation, pas de secret en log. Utilise ce skill pour instrumenter le code par construction et pour reviewer la dimension observabilité côté application. Se déclenche pour "observabilité", "logs", "logging", "ILogger", "OpenTelemetry", "Activity", "traces", "métriques", "health", "corrélation".
---

# Observability — Code (applicatif)

Skill **commun** : le canon d'observabilité **côté code**, partagé entre ceux qui écrivent le code
(instrumenté par construction) et ceux qui le reviewent. Une seule source de vérité — sinon le writer
instrumente une chose et le reviewer en vérifie une autre.

> Référencé par les writers (`us-implement`, `bug-fix`) **et** le reviewer applicatif (`review-back`).
> Le pendant infra (ServiceMonitor, alertes, dashboards, rétention) vit dans `shared-observability-ops`.

## Logs structurés

- **`ILogger`** avec message templates (`LogInformation("User {UserId} ...", id)`) — jamais de
  `Console.WriteLine` ni de concaténation/interpolation manuelle dans le message.
- **Niveaux corrects** : Trace/Debug pour le diagnostic, Information pour les faits métier notables,
  Warning pour l'anormal récupérable, Error pour l'échec. Tout en Information noie le signal.
- **JAMAIS de secret ni de PII en log** (mot de passe, token, clé, données personnelles).
- **Identifiant de corrélation** propagé (TraceId/ActivityId) pour relier les logs d'une requête.

## Traces & métriques (OpenTelemetry)

- Télémétrie câblée via **Commons.ServiceDefaults** / Aspire (`AddServiceDefaults`) — ne pas réinventer.
- **Spans** (`Activity`) sur les opérations significatives ; attributs utiles, **pas de PII** en attribut.
- **Métriques** sur les compteurs/latences qui comptent ; exposées via OTel, pas ad hoc. Câble les
  signaux **RED** (Rate / Errors / Duration) dès l'écriture du handler.

## Instrumentation des frontières

- **EF Core** : requêtes tracées (instrumentation DB), requêtes lentes visibles.
- **RabbitMQ** : contexte de trace **propagé** producteur→consommateur, publish/consume mesurés.
- **HTTP** : appels entrants et sortants instrumentés, contexte propagé entre services.

## Health checks (côté code)

- Enregistre les checks (`AddHealthChecks`) et expose **liveness** (le process est vivant) et
  **readiness** (prêt à recevoir du trafic) distincts. Readiness vérifie les dépendances critiques
  (DB, broker). Le câblage des **probes Kubernetes** sur ces endpoints relève d'`shared-observability-ops`.

## Rationalisations courantes (excuse → réfutation)

| Excuse | Réfutation |
|--------|-----------|
| « On ajoutera les logs quand ça plantera » | Quand ça plante, l'absence de logs t'aveugle au pire moment. On instrumente **avant** l'incident, pas pendant. |
| « Un `Console.WriteLine` suffit » | Pas de niveau, pas de structure, pas de corrélation, pas de collecte : invisible en prod. Utilise `ILogger`. |
| « Les métriques, c'est pour la prod, pas maintenant » | Sans métriques tu ne sais pas si ton chemin critique tient la charge. RED se câble dès l'écriture du handler. |
| « On log tout en Information » | Tout en Information noie le signal et explose les coûts. Niveaux corrects pour que Warning/Error veuillent dire quelque chose. |

## Red flags (signaux d'alarme — t'arrêter)

- Un `Console.WriteLine` (ou un log) sur un chemin applicatif au lieu d'`ILogger`.
- Un **secret ou une PII** loggé (mot de passe, token, clé, donnée personnelle).
- Un handler/endpoint critique sans **trace** (`Activity`) ni **métrique**.
- Pas d'**identifiant de corrélation** propagé sur une requête multi-service.
- Une frontière (EF Core, RabbitMQ, HTTP sortant) non instrumentée, ou pas de **health** liveness/readiness.

## Vérification (preuves exigées avant de dire « observable »)

1. La **télémétrie est présente sur les chemins critiques** (logs structurés, traces, métriques RED).
2. **Aucun secret ni PII en log** — vérifié (grep des champs sensibles, relecture des messages).
3. Les **endpoints health** (liveness/readiness) existent et ont été testés.
4. Ce qui n'a **pas** pu être instrumenté/vérifié est listé explicitement avec la raison — jamais de
   troncature silencieuse (doctrine « en cas de doute, demande »).

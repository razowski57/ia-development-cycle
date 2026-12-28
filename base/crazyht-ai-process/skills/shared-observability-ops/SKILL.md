---
name: shared-observability-ops
description: Canon d'observabilité infra/plateforme (Kubernetes, Prometheus/ServiceMonitor, alertes, dashboards, rétention, probes) — exploiter la télémétrie émise par les applications. Utilise ce skill pour configurer l'observabilité côté plateforme et pour reviewer cette dimension. Se déclenche pour "observabilité", "ServiceMonitor", "scrape", "alerte", "dashboard", "Prometheus", "Grafana", "probe", "rétention", "monitoring".
---

# Observability — Ops (plateforme/infra)

Skill **commun** : le canon d'observabilité **côté plateforme**, partagé entre ceux qui écrivent la
config infra (par construction) et ceux qui la reviewent. Il **exploite** la télémétrie émise par le
code (voir `shared-observability-code`) — il ne la produit pas.

> Référencé par le writer plateforme (`ops-change`) **et** le reviewer plateforme (`review-platform`).
> L'instrumentation du code (ILogger, Activity, métriques) vit dans `shared-observability-code`.

## Collecte de la télémétrie

- **Scrape / ServiceMonitor** (ou équivalent) déclaré pour chaque service exposant des métriques —
  un service instrumenté mais non collecté est aveugle.
- **Pipeline de logs** (collector → backend) configuré ; logs structurés agrégés et requêtables.
- **Traces** exportées vers le backend (sampling configuré), corrélables aux logs/métriques.

## Probes Kubernetes

- **Liveness** et **readiness** câblées sur les endpoints health applicatifs (voir `shared-observability-code`),
  seuils et délais (`initialDelaySeconds`, `timeout`, `failureThreshold`) réalistes — une readiness trop
  agressive coupe le trafic, une liveness trop laxiste laisse tourner un process mort.

## Dashboards & signaux

- Les signaux **RED** (Rate/Errors/Duration) par service et **USE** (Utilization/Saturation/Errors)
  par ressource alimentent des **dashboards lisibles** — pas un mur de courbes illisibles.

## Alertes

- **Alertes actionnables** : chaque alerte est reliée à un **signal** (RED/USE) **et** à une action
  (runbook) ; pas d'alerte bruyante qu'on finit par couper. Seuils justifiés, pas magiques.
- Pas d'alerte sur une cause sans impact (CPU haut sans dégradation de service) — alerte sur le **symptôme** vécu.

## Rétention & coûts

- **Rétention / échantillonnage** réglés par signal : assez pour diagnostiquer, sans coût ni bruit excessif.

## Rationalisations courantes (excuse → réfutation)

| Excuse | Réfutation |
|--------|-----------|
| « On ajoutera les dashboards/alertes après le déploiement » | Déployer sans observabilité, c'est piloter à l'aveugle dès la première minute de prod. Ça se câble **avec** le déploiement. |
| « Le service est instrumenté, c'est suffisant » | Une métrique non **collectée** (pas de ServiceMonitor/scrape) n'existe pas pour l'exploitation. |
| « On alerte sur tout, comme ça on voit tout » | L'alerte bruyante est ignorée, donc inutile. Alerte sur le symptôme actionnable, relié à un runbook. |
| « On garde tous les logs indéfiniment » | Coût et bruit explosent. Règle la rétention/échantillonnage par signal. |

## Red flags (signaux d'alarme — t'arrêter)

- Un service exposant des métriques **sans ServiceMonitor/scrape** déclaré.
- Une **alerte non reliée** à un signal actionnable ou sans runbook.
- Des **probes** absentes, ou des seuils irréalistes (readiness qui flappe, liveness jamais déclenchée).
- Pas de **rétention** réglée (logs/traces infinis ou trop courts pour diagnostiquer).
- Un dashboard illisible qui ne montre pas les signaux RED/USE du service.

## Vérification (preuves exigées avant de dire « observable »)

1. Chaque service du périmètre est **collecté** (scrape/ServiceMonitor) et ses signaux RED visibles.
2. Les **probes** liveness/readiness sont câblées et leurs seuils testés (rendu/diff vérifié).
3. Chaque alerte est reliée à un **signal actionnable + runbook** ; rétention réglée.
4. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

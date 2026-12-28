---
name: shared-subagent-driven-development
description: Exécuter un plan d'implémentation en déléguant chaque tâche à un sous-agent frais qui ne reçoit que le plan et les tests, suivi d'une revue en deux temps (conformité au spec, puis qualité). Utilise ce skill quand un coordinateur exécute un plan validé tâche par tâche. Se déclenche aussi pour "exécuter le plan", "implémenter par tâches", "déléguer l'implémentation", "subagent".
---

# Subagent-Driven Development

Skill **agnostique** d'exécution : *comment* un coordinateur déroule un plan validé. Inspiré
du pattern `shared-subagent-driven-development` d'obra/superpowers, adapté à notre modèle
coordinateur → workers en contexte isolé.

> Principe : le **coordinateur implémente** tâche par tâche à partir d'un brief focalisé (plan +
> tests), puis fait **revoir chaque tâche en deux temps** (conformité au spec, puis qualité) par un
> **worker frais**. Dans notre modèle, **seul le coordinateur édite** (D4) ; les workers de revue
> sont read-only et ne paient que leur périmètre (isolation de contexte = qualité + coût, §8).

## Pourquoi un brief focalisé + des revues fraîches

Travailler une tâche en traînant tout l'historique de session fait dériver (pistes abandonnées,
hypothèses révisées). Construis-toi un **brief par tâche** — plan de la tâche + tests à faire passer
+ conventions — et ignore le reste. Les workers de revue reçoivent **uniquement le périmètre de la
tâche** (le diff, pas ta session) : contexte frais à chaque passe, jugement non biaisé.

> Évolution possible (hors invariant actuel) : déléguer aussi l'**implémentation** à un sous-agent
> dédié exigerait de relâcher D4 (workers read-only) — à trancher au pilote, pas acquis.

## Le cycle, par tâche

1. **Extrais la tâche** du plan validé : énoncé complet, fichiers concernés, tests attendus.
2. **Implémente la tâche toi-même** (coordinateur — tu portes `edit`) en **TDD** (red-green-refactor,
   voir `shared-tdd`), à partir de ton brief focalisé. Teste, auto-relis.
3. **Revue de conformité (spec)** : dépêche un worker frais (`review-back`/`review-front`) qui vérifie
   que le résultat fait *ce que le plan demandait* — ni plus, ni moins. Écart → tu corriges.
4. **Revue de qualité** : une seconde passe (même worker, posture *corriger*) vérifie conventions,
   bugs, couverture des comportements. Findings → tu corriges (les workers ne touchent rien).
5. **Tâche suivante.** N'interromps pas pour demander « je continue ? » entre deux tâches : le
   plan est validé, déroule-le. Les seuls arrêts légitimes : tâche **bloquée** que tu ne peux
   pas résoudre, ambiguïté réelle (doctrine D14), ou plan terminé.

Quand toutes les tâches sont faites : une **revue d'ensemble** sur l'implémentation complète,
puis handoff (`self-review` côté delivery).

## Quand l'utiliser

- **Oui** : plan validé, tâches **largement indépendantes**, exécution dans la session courante.
- **Non** : pas encore de plan (brainstorme/planifie d'abord), tâches **fortement couplées**
  (exécution séquentielle classique), ou besoin d'un gate humain entre chaque tâche.

## Red flags

- Tu traînes tout l'historique de session dans une tâche au lieu d'un brief focalisé.
- Tu fusionnes les deux revues en une seule (la conformité au spec et la qualité ne regardent
  pas la même chose — voir famille review).
- Tu t'arrêtes à chaque tâche pour un point d'étape : le plan est validé, ce sont des tokens et
  du temps perdus.
- Une tâche « presque bonne » passe sans repasser au vert : non — la revue corrige jusqu'au vert.

## Vérification (avant de dire « plan exécuté »)

1. Chaque tâche du plan a été implémentée, revue (spec **puis** qualité), et est **verte**.
2. La suite complète passe (commande lancée, sortie lue).
3. Les écarts au plan assumés en cours de route sont listés explicitement — jamais en silence.

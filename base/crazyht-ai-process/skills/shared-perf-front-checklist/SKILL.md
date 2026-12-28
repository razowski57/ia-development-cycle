---
name: shared-perf-front-checklist
description: Canon de performance front de la stack (React 19, Tailwind 4, shadcn/ui) — Core Web Vitals, rendus, bundle, images, data fetching. Utilise ce skill pour écrire des interfaces performantes par construction et pour reviewer la dimension perf. Se déclenche pour "performance", "perf", "Core Web Vitals", "LCP", "INP", "CLS", "bundle", "lazy", "re-render", "mémoïsation".
---

# Perf Front Checklist

Skill **commun** : le canon performance front **partagé** entre ceux qui écrivent l'UI (perf par
construction) et ceux qui la reviewent. Une seule source de vérité — sinon le writer optimise une
chose et le reviewer en vérifie une autre. Règle d'or : **mesurer, pas deviner**.

> Référencé par `review-front` (posture *juger*/*chercher*) **et** par les writers
> (`us-implement`, `bug-fix`, posture *construire*). Mêmes règles des deux côtés.

## Core Web Vitals (cibles)

- **LCP** ≤ 2,5 s : rendre vite le plus gros élément visible (image hero, titre) — pas derrière une cascade.
- **INP** ≤ 200 ms : la réponse aux interactions ; éviter le JS bloquant sur le clic/la frappe.
- **CLS** ≤ 0,1 : réserver les dimensions (images, embeds, skeletons) — pas de saut de mise en page.

## Rendus React

- Mémoïsation **utile** seulement : `memo`/`useMemo`/`useCallback` quand un coût ou une identité de
  référence le justifie — **mémoïser partout** ajoute du coût et de la complexité sans gain.
- **Clés de listes stables** (id métier), jamais l'index si la liste change.
- Éviter les **re-renders** inutiles : remonter l'état au bon niveau, ne pas recréer objets/handlers
  passés en props à chaque rendu, découper les contextes trop larges.
- **Virtualiser** les longues listes (centaines+ d'éléments) au lieu de tout monter dans le DOM.

## Bundle

- **Code-splitting** par route et par écran ; **`React.lazy`** / `import()` dynamique pour le lourd
  (éditeurs, graphes, modales rares) — ne pas l'embarquer dans le bundle initial.
- **Tree-shaking** : imports nommés, pas d'import de barils entiers ; surveiller le **poids** ajouté.
- Un budget de bundle existe et il est respecté — une dépendance lourde se justifie.

## Images

- **Dimensions** explicites (width/height ou aspect-ratio) pour éviter le CLS.
- **Lazy-loading** (`loading="lazy"`) sous la ligne de flottaison ; charger en priorité le LCP.
- Formats modernes (AVIF/WebP), tailles servies adaptées au viewport.

## Data fetching

- Éviter les **cascades/waterfalls** : paralléliser les requêtes indépendantes. Si la requête de
  tête est redondante (sa donnée est déjà fournie ailleurs), ce n'est pas un sujet de
  parallélisation : c'est le finding « source de données redondante » de
  `shared-react-review-checklist`, où la cascade se cite en conséquence.
- **Cache** et déduplication (React Query/RSC) ; pas de refetch à chaque rendu.
- Pas de **sur-fetch** : ne demander que les champs/pages nécessaires, paginer côté serveur.

## Coût runtime Tailwind / shadcn

- Attention aux composants shadcn recomposés qui re-render largement ; mémoïser les sous-arbres coûteux.
- Classes conditionnelles lourdes / `cn()` dans des boucles chaudes : à surveiller au profilage.

## Rationalisations courantes (excuse → réfutation)

| Excuse | Réfutation |
|--------|-----------|
| « Ça marche vite sur ma machine » | Ta machine n'est pas un mobile milieu de gamme sur réseau lent. La perf se **mesure** sur des conditions réalistes, pas ressentie. |
| « On optimisera si c'est lent » | Sans mesure tu ne sauras jamais que c'est lent, et le coût se paie déjà en prod. Pose les bons réflexes (lazy, virtualisation, clés) dès l'écriture. |
| « La mémoïsation partout = plus rapide » | `memo`/`useMemo` ont un coût (comparaisons, mémoire). Mémoïser sans profil ajoute de la complexité et peut **ralentir**. Mesure avant. |
| « Le bundle, on s'en fiche » | Chaque Ko bloque le LCP et l'INP au premier chargement. Un gros composant non lazy alourdit tout le monde, même ceux qui ne l'ouvrent pas. |

## Red flags (signaux d'alarme — t'arrêter)

- Une longue liste rendue **sans virtualisation**.
- Un gros composant (éditeur, graphe, modale rare) **importé statiquement**, pas en `lazy`.
- `useMemo`/`useCallback`/`memo` ajoutés **sans cause mesurée**.
- `key={index}` sur une liste qui change.
- Des requêtes en **cascade** là où elles pourraient être parallèles, ou un **sur-fetch** évident
  (si la requête est redondante, voir « source de données redondante » dans
  `shared-react-review-checklist`).
- Une image sans dimensions (CLS) ou un asset lourd non lazy bloquant le LCP.

## Vérification (preuves exigées avant de dire « performant »)

1. **Lighthouse et/ou le React Profiler ont été lancés** — LCP/INP/CLS lus, re-renders inspectés.
2. Le **budget de bundle** a été vérifié ; tout ajout lourd est justifié ou splitté en `lazy`.
3. Toute optimisation s'appuie sur une **mesure avant/après** — pas sur une intuition.
4. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

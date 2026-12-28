---
name: shared-react-review-checklist
description: Plancher de correctness front d'une review React/TypeScript — dépendances de hooks et stale closures, cleanup d'effets, état dérivé vs source de vérité, source de données redondante, clés de listes, états loading/error/empty, divergence et parité de rendu des états, formulaires RHF+Zod. Utilise ce skill pour écrire du React correct par construction et pour reviewer la dimension correctness front. Se déclenche pour "hook", "useEffect", "stale closure", "re-render", "clé de liste", "état dérivé", "requête redondante", "loading error empty", "état vide", "parité des états".
---

# React Review Checklist

Skill **commun** : le **plancher de correctness front** partagé entre ceux qui écrivent le code
React/TypeScript (correct par construction) et ceux qui le reviewent (`review-front`). Mêmes points
des deux côtés — une seule source de vérité.

> Référencé par `review-front` (postures *juger*/*corriger*/*chercher*) **et** par les writers
> (`us-implement`, `bug-fix`, posture *construire*). Le **comment** (matrice, sévérité) vient de
> `shared-review-protocol`.
>
> Ce plancher couvre la **correctness**. L'accessibilité vit dans `shared-a11y-checklist`, la
> performance perçue dans `shared-perf-front-checklist`, les conventions dans `react-clean-code` —
> ne les duplique pas.

## Hooks & closures

- **Tableau de dépendances exhaustif** : toute valeur du scope lue dans `useEffect`/`useMemo`/
  `useCallback` y figure (vérifie que `react-hooks/exhaustive-deps` est passé — `OK` dans la
  matrice, ne le re-signale pas).
- **Stale closures** : un callback qui capture une valeur figée d'un render précédent (handler dans
  un effet sans dépendance, `setInterval`/`setTimeout` qui lit un état périmé). Préférer la forme
  fonctionnelle de `setState`.
- Pas de hook appelé **conditionnellement** ou dans une boucle (règle des hooks).

## Effets

- **Cleanup** présent quand l'effet ouvre quelque chose : abonnement, timer, listener,
  `AbortController` sur un `fetch`. Une fuite d'abonnement est un finding.
- **Courses async** : un `fetch` dans un effet sans garde (`ignore`/`AbortController`) → réponse
  d'une requête obsolète qui écrase la récente. Classique sur changement rapide de params.
- Un effet qui ne fait que **dériver de l'état** ne devrait pas exister (voir section suivante).

## État

- **État dérivé vs source de vérité** : ce qui se calcule depuis les props/l'état ne se stocke pas
  dans un `useState` resynchronisé par un effet — calcule au render (ou `useMemo`).
- **Source de données redondante** : une requête, un effet ou un état qui va chercher une
  information que l'écran obtient déjà d'une autre source (la liste qu'il charge, la réponse
  d'un autre appel, une prop, le cache) est un finding `majeur` de conception, même quand le
  résultat affiché est juste. L'écran tient alors deux sources de vérité pour une même donnée :
  elles peuvent se contredire (une écriture entre les deux appels), elles coûtent un aller-retour
  de plus, et elles enchaînent souvent les chargements en cascade.
  - **Comment le voir** : pour chaque appel réseau ajouté, demande ce qu'il apprend que l'écran
    ne sait pas déjà. Si la réponse se déduit d'une donnée déjà chargée ou demandée dans le même
    rendu (une liste non filtrée vide dit « aucun élément », un total accompagne la page, le
    détail d'un élément est déjà dans la liste affichée, les droits sont déjà dans le profil
    chargé, les options d'un select viennent déjà de la réponse de la page), l'appel est
    redondant. Vérifie aussi le chemin inverse : l'appel existant pourrait-il porter
    l'information (un champ de plus dans la réponse) plutôt qu'un second appel ?
  - **Preuve** : le `fichier:ligne` de l'appel redondant et celui de la source qui porte déjà la
    donnée, avec la déduction qui les relie (la condition sous laquelle l'une implique l'autre).
  - **Ne pas confondre** : la cascade, le double chargement ou la requête perdue qui en découlent
    sont des conséquences, à citer dans le même finding, pas à rendre comme un finding de
    performance séparé.
  - **Second appel motivé** : un appel qui ramène une donnée plus fraîche ou faisant autorité
    (contrôle avant une action, polling), ou un détail absent de la première source, n'est pas
    redondant quand le code ou la PR dit pourquoi. Sans motif écrit, c'est le finding `majeur`.
  - **Côté écriture** : avant d'ajouter un appel, cherche si la donnée est déjà là ou si l'appel
    existant peut la porter.
- État levé au bon niveau (pas dupliqué entre parent et enfant), pas de prop drilling abusif quand
  un contexte/un store est la convention du repo (`react-architecture`).

## Rendu de listes

- **Clés stables et uniques** — jamais l'index si la liste peut être réordonnée/filtrée/insérée
  (état de composant qui « saute » d'une ligne à l'autre).

## États d'UI

- **`loading` / `error` / `empty`** explicitement gérés pour toute donnée asynchrone — pas
  seulement le cas passant. Un écran qui n'a pas d'état d'erreur est un finding.
- **États reconstruits à côté du composant transverse** : quand un état (vide, erreur,
  chargement, désactivé) passe par une autre branche que l'état nominal, et que cette branche
  contourne le composant transverse qui dessine les autres états, deux findings distincts se
  jugent. La règle vaut pour **tout composant** du design system ou du socle commun, pas
  seulement pour les listes. Exemples :
  - un message d'erreur posé sous un formulaire, alors que le composant de formulaire ou de
    champ a un emplacement pour les erreurs ;
  - un squelette de chargement dessiné à la main à côté d'une carte ou d'un panneau qui expose
    une prop `loading` ;
  - un texte « aucune option » posé autour d'un select ou d'un combobox qui sait rendre sa liste
    vide ;
  - une étape vide d'un stepper, ou un contenu de modale, recomposé hors de son conteneur ;
  - un tableau ou une liste dessinés à la main pour un état que le composant de données sait
    rendre.

  Les deux findings peuvent coexister sur le même code, et chacun reste un finding à part
  entière (son identifiant, sa sévérité, sa preuve), même quand une seule correction les règle
  tous : cite alors la correction commune dans chacun, sans les fondre dans un autre finding
  (une source de données redondante, par exemple).
  - **Divergence de conception** : `majeur` dès le constat, quel que soit le rendu. L'écran
    diverge du composant, et toute évolution de celui-ci laissera la copie en arrière.
    - Le composant sait rendre l'état (prop, slot) : la correction porte sur l'écran, qui doit
      le lui demander.
    - Le composant ne sait pas le rendre : l'écran contourne un manque du composant. La correction
      porte sur le composant transverse (stack de correction `front`), et le finding nomme ce qui manque (un emplacement
      pour un état riche, par exemple).
    - **Preuve** : le `fichier:ligne` de la branche et l'API du composant (la prop présente et
      inutilisée, ou absente).
  - **Parité de rendu** : le design system conditionne souvent ses styles à la structure
    (sélecteur d'enfant `[conteneur] > [table]` ou `[champ] > [message]`, `:has()`, conteneur
    attendu, variable CSS posée par le parent). Sorti de son
    conteneur, l'élément perd sa largeur, son cadre ou son espacement, et aucun test jsdom ne le
    voit, faute de mise en page. Compare la structure DOM des deux branches.
    - **Preuve** : le `fichier:ligne` des deux branches, et la règle qui conditionne le style,
      lue là où vit le composant du design system : dans le dépôt (composant copié, à la shadcn)
      ou dans `node_modules`, en CSS ou en classes utilitaires de structure (variantes Tailwind
      `[&>table]:…`, `has-[…]:`, `*:`).
    - **Confirmation exigée** : l'écart se constate sur le rendu, dans l'application lancée ou
      dans une capture fournie. Lire le CSS prouve la règle, pas le rendu : « vérifié sur le
      CSS » n'est pas une confirmation. Sans constat du rendu, le finding porte le statut
      `à vérifier` et la ligne de parité de la matrice est `non concluant`, jamais `finding`
      confirmé ni `OK`, avec ce qui manque pour conclure.
    - **Sévérité** : un écart suspecté, preuves à l'appui, se classe `majeur` avec le statut
      `à vérifier` tant que le rendu n'a pas été constaté. Le constat confirme `majeur` si le
      rendu s'écarte de celui des autres écrans de l'application (largeur, cadre, espacement), et
      retire le finding de parité sinon. Le finding de divergence, lui, demeure.
  - **Côté écriture** : demande l'état au composant. S'il ne sait pas le rendre, fais évoluer le
    composant (ou demande-le à qui en a la charge) plutôt que de reconstruire l'état à côté : le
    contournement sera relevé en revue comme une divergence `majeur`.

## Formulaires

- React Hook Form + **Zod** : schéma de validation présent, erreurs affichées et associées au champ,
  état de soumission (disabled/pending) géré.

## Performance perçue (pointeurs)

Re-renders inutiles, `memo`/`useCallback` **là où c'est justifié** (pas de mémoïsation prématurée).
Le détail vit dans `shared-perf-front-checklist`.

## Design (échelle de l'unité)

> **Frontière avec la review d'architecture** — le critère est l'échelle : *ce finding survit-il en
> ne regardant qu'un seul fichier ?* Si oui il est ici ; s'il faut voir deux modules pour le
> constater, il appartient à `shared-architecture-review-checklist`. Le **principe** est écrit une
> seule fois, là-bas ; ce qui suit en est l'expression idiomatique de cette stack.

- **Responsabilité** — un composant qui charge ses données, tient son état et se dessine ; un hook
  qui fait deux choses sans rapport. Le découpage se juge sur les raisons de changer, pas sur le
  nombre de lignes.
- **Connaissance dupliquée** — une règle de validation écrite en Zod **et** redite dans un
  gestionnaire d'événement ; une route ou une clé d'API en littéral alors qu'un module la déclare ;
  un type recopié à la main alors que le client généré l'exporte.
- **Généralisation prématurée** — un hook « générique » à un seul appelant ; un composant dont les
  props booléennes multiplient les variantes qu'aucun écran n'utilise ; un `context` créé pour un
  état que deux composants voisins se passeraient en props.
- **Abstraction qui fuit** — un hook qui rend le client HTTP au lieu de la donnée ; un type généré
  exposé tel quel dans la signature d'un composant de présentation.
- **Substitution** — un composant dont le contrat change selon une prop (« si `variant=x`, alors
  `onSelect` ne sera pas appelé »), ce qu'aucun type n'exprime.

## Tests

La couverture des comportements modifiés relève de `shared-test-coverage-checklist` — applique-le.

## Restitution

Termine par la **matrice de couverture** (`shared-review-protocol`) : une ligne par section
(hooks, effets, état, listes, états d'UI, formulaires) avec verdict + preuve (`tsc --noEmit`, lint,
tests RTL passés, ou `fichier:ligne`). La ligne « état » cite, pour chaque appel réseau ajouté,
la source qui le rend nécessaire, ou le finding de redondance. Pour un état reconstruit à côté du composant transverse, la ligne
« états d'UI » rend deux verdicts : la divergence (preuve : l'API du composant) et la parité
(preuve : les branches comparées, la règle CSS et la confirmation sur le rendu). Sans
confirmation, la parité est `non concluant`, jamais `OK`.

## Red flags (t'arrêter)

- Un `fetch` dans un effet sans annulation ni garde de course.
- L'index utilisé comme clé sur une liste mutable.
- Un état dérivé stocké et resynchronisé par un `useEffect`.
- Une donnée async sans état `error`.
- Un état d'UI reconstruit à côté du composant qui dessine les autres états, avec ou sans son enveloppe.
- Un appel réseau dont la réponse se déduit d'une donnée que l'écran charge déjà.
- Un finding de parité de rendu conclu sans que personne ait vu l'écran.

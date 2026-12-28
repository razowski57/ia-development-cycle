# Bibliothèque de patterns visuels

Chaque concept majeur d'un diagramme devrait utiliser le pattern visuel qui reflète son comportement. Pour les diagrammes multi-concepts, **utilise un pattern différent par concept** — pas de cartes ni de grilles uniformes.

### Éventail (Fan-Out, un-vers-plusieurs)
Élément central avec des flèches rayonnant vers plusieurs cibles. À utiliser pour : sources, PRD, causes racines, hubs centraux.
```
        ○
       ↗
  □ → ○
       ↘
        ○
```

### Convergence (Many-to-One, plusieurs-vers-un)
Plusieurs entrées fusionnant via des flèches vers une sortie unique. À utiliser pour : agrégation, entonnoirs, synthèse.
```
  ○ ↘
  ○ → □
  ○ ↗
```

### Arbre (Tree, hiérarchie)
Ramification parent-enfant avec des lignes de connexion et du texte libre (pas besoin de boîtes). À utiliser pour : systèmes de fichiers, organigrammes, taxonomies.
```
  label
  ├── label
  │   ├── label
  │   └── label
  └── label
```
Utilise des éléments `line` pour le tronc et les branches, du texte libre pour les libellés.

### Spirale/Cycle (Spiral/Cycle, boucle continue)
Éléments en séquence avec une flèche revenant au départ. À utiliser pour : boucles de rétroaction, processus itératifs, évolution.
```
  □ → □
  ↑     ↓
  □ ← □
```

### Nuage (Cloud, état abstrait)
Ellipses qui se chevauchent, de tailles variées. À utiliser pour : contexte, mémoire, conversations, états mentaux.

### Chaîne de montage (Assembly Line, transformation)
Entrée → Boîte de traitement → Sortie avec un avant/après clair. À utiliser pour : transformations, traitement, conversion.
```
  ○○○ → [PROCESS] → □□□
  chaos              order
```

### Côte à côte (Side-by-Side, comparaison)
Deux structures parallèles avec un contraste visuel. À utiliser pour : avant/après, options, compromis.

### Écart/Rupture (Gap/Break, séparation)
Espace blanc visuel ou barrière entre les sections. À utiliser pour : changements de phase, réinitialisations de contexte, frontières.

### Les lignes comme structure
Utilise des lignes (type : `line`, pas des flèches) comme éléments structurels principaux plutôt que des boîtes :
- **Frises chronologiques (timelines)** : Ligne verticale ou horizontale avec de petits points (ellipses de 10-20px) à intervalles, libellés en texte libre à côté de chaque point
- **Structures d'arbre** : Ligne de tronc verticale + lignes de branches horizontales, avec des libellés en texte libre (pas besoin de boîtes)
- **Séparateurs** : Lignes fines en pointillés pour séparer les sections
- **Épines dorsales de flux** : Une ligne centrale à laquelle les éléments se rapportent, plutôt que de connecter des boîtes

```
Timeline:           Tree:
  ●─── Label 1        │
  │                   ├── item
  ●─── Label 2        │   ├── sub
  │                   │   └── sub
  ●─── Label 3        └── item
```

Les lignes + le texte libre produisent souvent un résultat plus net que les boîtes + le texte contenu.

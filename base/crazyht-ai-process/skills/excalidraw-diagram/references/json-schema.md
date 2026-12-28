# Schéma JSON Excalidraw

## Types d'éléments

| Type | À utiliser pour |
|------|---------|
| `rectangle` | Processus, actions, composants |
| `ellipse` | Points d'entrée/sortie, systèmes externes |
| `diamond` | Décisions, conditions |
| `arrow` | Connexions entre formes |
| `text` | Libellés à l'intérieur des formes |
| `line` | Connexions sans flèche |
| `frame` | Conteneurs de regroupement |

## Propriétés communes

Tous les éléments partagent celles-ci :

| Propriété | Type | Description |
|----------|------|-------------|
| `id` | string | Identifiant unique |
| `type` | string | Type d'élément |
| `x`, `y` | number | Position en pixels |
| `width`, `height` | number | Taille en pixels |
| `strokeColor` | string | Couleur de bordure (hex) |
| `backgroundColor` | string | Couleur de remplissage (hex ou "transparent") |
| `fillStyle` | string | "solid", "hachure", "cross-hatch" |
| `strokeWidth` | number | 1, 2 ou 4 |
| `strokeStyle` | string | "solid", "dashed", "dotted" |
| `roughness` | number | 0 (lisse), 1 (défaut), 2 (rugueux) |
| `opacity` | number | 0-100 |
| `seed` | number | Graine aléatoire pour la rugosité |

## Propriétés spécifiques au texte

| Propriété | Description |
|----------|-------------|
| `text` | Le texte affiché |
| `originalText` | Identique à text |
| `fontSize` | Taille en pixels (16-20 recommandé) |
| `fontFamily` | 3 pour monospace (utilise celui-ci) |
| `textAlign` | "left", "center", "right" |
| `verticalAlign` | "top", "middle", "bottom" |
| `containerId` | ID de la forme parente |

## Propriétés spécifiques aux flèches

| Propriété | Description |
|----------|-------------|
| `points` | Tableau de coordonnées [x, y] |
| `startBinding` | Connexion à la forme de départ |
| `endBinding` | Connexion à la forme d'arrivée |
| `startArrowhead` | null, "arrow", "bar", "dot", "triangle" |
| `endArrowhead` | null, "arrow", "bar", "dot", "triangle" |

## Format de liaison (binding)

```json
{
  "elementId": "shapeId",
  "focus": 0,
  "gap": 2
}
```

## Arrondi des rectangles

À ajouter pour des coins arrondis :
```json
"roundness": { "type": 3 }
```

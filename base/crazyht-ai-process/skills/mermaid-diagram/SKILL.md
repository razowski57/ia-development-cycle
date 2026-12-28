---
name: mermaid-diagram
description: Conventions pour la génération de diagrammes Mermaid (flowchart, sequence, class, state). Gère le choix du layout, de la direction, le rendu PNG et la comparaison visuelle. Utilise ce skill dès qu'un diagramme Mermaid (hors ERD) est nécessaire dans un document. Se déclenche aussi pour "diagramme mermaid", "flowchart", "diagramme de séquence", "diagramme de classe", "machine à états".
---

# Mermaid Diagram — Conventions Générales

Skill transversal qui définit les conventions pour tous les diagrammes Mermaid (hors ERD, couvert par le skill `mermaid-erd`).

## Types supportés

| Type | Syntaxe | Usage |
|------|---------|-------|
| `flowchart` | `flowchart TB/LR` | Flux de processus, pipelines, fan-out |
| `sequenceDiagram` | `sequenceDiagram` | Interactions entre composants/services |
| `classDiagram` | `classDiagram` | Structure de classes, interfaces |
| `stateDiagram-v2` | `stateDiagram-v2` | Machine à états, transitions |

## Organisation AVANT le rendu — le premier jet se gagne ici

La lisibilité ne se rattrape pas au rendu : elle se décide **avant**, dans la structure. Le
layout (dagre/elk) optimise un graphe *déjà bien organisé* — il ne sauve pas un graphe mal pensé.
Applique ces règles **à la génération**, pas en correction :

1. **Bon type** : un flux = `flowchart` ; des échanges dans le temps = `sequenceDiagram` ; un cycle de vie = `stateDiagram-v2`. Mauvais type = illisible quel que soit le layout. **Une architecture ne se met PAS dans un flowchart → `c4-diagram`.**
2. **Plafond ~15-20 nœuds.** Au-delà, illisible : découpe, ou monte d'un niveau d'abstraction (regroupe / passe en C4).
3. **Groupe en couches** : dès qu'il y a plusieurs responsabilités, des `subgraph` nommés (couche, module, contexte). La structure visible porte le sens (test d'isomorphisme — voir `shared-diagram-style`).
4. **Pas de nœud hub** : un nœud relié à (presque) tout illisibilise le graphe → façade/intermédiaire, ou repense le découpage.
5. **Ordre de déclaration = ordre de lecture** : déclare les nœuds dans le sens du flux pour limiter les arêtes qui repartent en arrière (source n°1 de croisements).
6. **Une direction, cohérente** : `TB` hiérarchies/fan-out, `LR` pipelines (voir Directions).
7. **Style & libellés** : applique le canon `shared-diagram-style` (palette sémantique, formes = sens, arêtes = intention, légende).

## Règle d'optimisation du layout (OBLIGATOIRE)

Une fois la structure organisée (ci-dessus), pour chaque diagramme :

1. **Valider la syntaxe** : un `.mmd` dont le rendu échoue se corrige avant tout le reste (pas de variantes d'un diagramme cassé).
2. **Générer les combinaisons** layout × direction pertinentes en `.mmd` locaux.
3. **Rendre chaque variante en PNG** via Kroki (voir *Rendu PNG* plus bas).
4. **Critiquer contre la rubrique** (plus bas) : ouvre chaque PNG et confronte-le aux Red flags — pas « laquelle je préfère » mais « laquelle ne déclenche **aucun** red flag ». Si toutes en déclenchent, le problème est l'**organisation**, pas le layout : reviens à la section précédente.
5. **Ne garder que la meilleure** dans le document, supprimer les `.mmd`/PNG temporaires.

### Combinaisons à tester

| Type de diagramme | Combinaisons à tester |
|-------------------|----------------------|
| `flowchart` | dagre TB, dagre LR, elk TB, elk LR |
| `sequenceDiagram` | dagre (pas de direction), elk |
| `classDiagram` | dagre TB, dagre LR, elk TB, elk LR |
| `stateDiagram-v2` | dagre TB, dagre LR, elk |

### Syntaxe du frontmatter layout

```yaml
---
config:
  layout: elk
---
flowchart TB
  ...
```

```yaml
---
config:
  layout: dagre
---
flowchart LR
  ...
```

## Bonnes pratiques

### Fan-out (1 → N)

Utiliser la syntaxe `&` pour un résultat compact et symétrique :

```
A --> B & C & D
```

Préférer `dagre TB` pour les fan-out — produit un arbre propre.

### Directions

| Direction | Quand l'utiliser |
|-----------|-----------------|
| `TB` (top-bottom) | Hiérarchies, arbres, fan-out, flux descendant |
| `LR` (left-right) | Flux linéaires, pipelines, timelines |
| `BT` (bottom-top) | Rarement — résultat final en haut |
| `RL` (right-left) | Rarement — flux inversé |

### Layouts

| Layout | Quand l'utiliser |
|--------|-----------------|
| `dagre` (défaut) | Diagrammes simples, peu de nœuds, fan-out |
| `elk` | Diagrammes complexes, beaucoup de connexions, meilleur routage des flèches |

## Rendu PNG

**Backend unique : Kroki en local** (voir `mcp/`) — via le MCP `kroki` si configuré, sinon **le même
Kroki en Docker, appelé en HTTP**. Le repli reste Kroki : ne pas retomber sur `mermaid-cli`.

```bash
# Repli sans MCP — même backend, appel direct
curl -f -X POST --data-binary @file.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/png -o file.png

# SVG (vectoriel)
curl -f -X POST --data-binary @file.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/svg -o file.svg
```

Le conteneur exige un **compagnon** pour Mermaid — voir `mcp/README.md`, l'image seule renvoie `503`.

Le `-f` est **obligatoire**, pas décoratif : sans lui, `curl` écrit le corps d'erreur dans le fichier
de sortie et rend `0`. Un `503` produit alors un `file.png` de 46 octets contenant
`Error 503: Connection refused` — un « PNG » qui est un message d'erreur, et rien ne signale l'échec.
Avec `-f`, `curl` sort en `22` et n'écrit rien.

La taille et le routage se règlent dans le **frontmatter de la source** (`layout: elk` sur les
diagrammes denses), que Kroki honore — pas en option de ligne de commande.

> **Pourquoi pas `mermaid-cli`** : `mmdc` dépend des versions de Node **et** du paquet installées sur
> le poste. Deux développeurs produisent alors des rendus différents (dimensions, fond) à partir
> d'une source identique, et le PNG versionné change à chaque changement de machine. Le conteneur
> épingle la version du moteur, visible sur `/health`.

> **Kroki rend le Mermaid sur fond transparent** et n'expose **aucune** option pour le changer : ni
> en-tête `Kroki-Diagram-Options-Background`, ni `-Theme`, ni `config.themeVariables.background` dans
> le frontmatter — les trois testés, sans effet. Un PNG transparent à texte foncé est **illisible sur
> un lecteur en thème sombre**, GitHub compris. Aplatir sur blanc après rendu — `mogrify` est la
> variante d'ImageMagick prévue pour l'écriture **en place** :
>
> ```bash
> mogrify -background white -flatten file.png
> ```

Après le rendu, **toujours ouvrir l'image** pour vérifier que le texte est lisible et les flèches ne se croisent pas.

## Styles

Le style suit le canon commun **`shared-diagram-style`** (palette sémantique, formes = sens,
libellés d'intention, légende, contraste) — applique-le, ne réinvente pas de couleurs. Syntaxe :

```
style NODE fill:#dbeafe,stroke:#1e40af,stroke-width:2px
```

## Rubrique de lisibilité (Red flags — si l'un est vrai, reprends)

- Des flèches qui se **croisent** alors qu'un réordonnancement les éviterait.
- Un **nœud hub** relié à presque tout.
- **Plus de ~20 nœuds**, ou plusieurs responsabilités **sans `subgraph`**.
- Un **libellé d'arête** qui est une phrase, ou un verbe nu (« utilise »).
- Du **texte illisible** à la taille de rendu réelle (vérifié sur l'image, pas dans l'éditeur).
- Une **architecture** dessinée en flowchart au lieu de C4 (`c4-diagram`).
- Des **couleurs sans légende** ou décoratives (voir `shared-diagram-style`).

## Vérification (avant d'insérer le diagramme)

1. Le diagramme a été **rendu et l'image ouverte/relue** à sa taille réelle.
2. **Aucun red flag** de la rubrique ci-dessus ne subsiste.
3. Le canon `shared-diagram-style` est appliqué (palette, formes, légende).
4. Un diagramme trop dense est **découpé** et le manque dit explicitement — jamais un diagramme « à peu près » livré en silence (doctrine « en cas de doute, demande »).

## Relation avec les autres skills

- **`shared-diagram-style`** : le canon visuel commun (palette, formes, libellés, légende) — appliqué par tous les diagrammes.
- **`c4-diagram`** : pour les diagrammes d'**architecture** (modèle C4, un diagramme par niveau) — n'utilise pas un flowchart pour ça.
- **`mermaid-erd`** : spécialisé erDiagram — conventions propres (schema.Table, contraintes, catégories). Mêmes règles de rendu/comparaison dagre vs elk.
- **`excalidraw-diagram`** : pour les schémas visuels complexes qui dépassent Mermaid.
- **Skills de documentation** (spec, migration, user-doc) : référencent ce skill pour les diagrammes Mermaid inline.

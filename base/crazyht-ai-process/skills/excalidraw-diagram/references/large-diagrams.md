# Stratégie pour les diagrammes volumineux / complets

**Pour les diagrammes complets ou techniques, tu DOIS construire le JSON une section à la fois.** N'essaie PAS de générer le fichier entier en une seule passe. C'est une contrainte stricte — Claude Code a une limite de sortie d'environ 32 000 tokens par réponse, et un diagramme complet la dépasse facilement en une fois. Et même si ce n'était pas le cas, tout générer d'un coup mène à une moindre qualité. Section par section, c'est mieux à tous égards.

## Le flux de travail section par section

**Phase 1 : construire chaque section**

1. **Crée le fichier de base** avec l'enveloppe JSON (`type`, `version`, `appState`, `files`) et la première section d'éléments.
2. **Ajoute une section par modification.** Chaque section reçoit sa propre passe dédiée — prends ton temps avec elle. Réfléchis soigneusement à la mise en page, à l'espacement et à la façon dont cette section se connecte à ce qui existe déjà.
3. **Utilise des IDs descriptifs sous forme de chaînes** (ex. `"trigger_rect"`, `"arrow_fan_left"`) pour que les références entre sections soient lisibles.
4. **Espace de noms des graines par section** (ex. la section 1 utilise 100xxx, la section 2 utilise 200xxx) pour éviter les collisions.
5. **Mets à jour les liaisons entre sections** au fur et à mesure. Quand l'élément d'une nouvelle section doit se lier à un élément d'une section précédente (ex. une flèche reliant des sections), modifie le tableau `boundElements` de l'élément antérieur en même temps.

**Phase 2 : revoir l'ensemble**

Une fois toutes les sections en place, relis le JSON complet et vérifie :
- Les flèches entre sections sont-elles correctement liées aux deux extrémités ?
- L'espacement global est-il équilibré, ou certaines sections sont-elles serrées tandis que d'autres ont trop d'espace blanc ?
- Les IDs et les liaisons font-ils tous référence à des éléments qui existent réellement ?

Corrige tout problème d'alignement ou de liaison avant le rendu.

**Phase 3 : rendre & valider**

Exécute maintenant la boucle rendre-visualiser-corriger de `references/render-and-validate.md`. C'est là que tu repéreras les problèmes visuels qui ne sautent pas aux yeux à partir du JSON — chevauchements, coupures, composition déséquilibrée.

## Limites de section

Planifie tes sections autour des regroupements visuels naturels du plan du diagramme. Un grand diagramme typique pourrait se découper en :

- **Section 1** : Point d'entrée / déclencheur
- **Section 2** : Première décision ou routage
- **Section 3** : Contenu principal (section héros — peut être la plus grande section unique)
- **Section 4-N** : Phases restantes, sorties, etc.

Chaque section doit être compréhensible indépendamment : ses éléments, ses flèches internes et toute référence croisée vers les sections adjacentes.

## Ce qu'il NE faut PAS faire

- **Ne génère pas le diagramme entier en une seule réponse.** Tu atteindras la limite de tokens de sortie et produiras un JSON tronqué et cassé. Même si le diagramme est assez petit pour tenir, le découper en sections donne de meilleurs résultats.
- **N'utilise pas d'agent de codage** pour générer le JSON. L'agent n'aura pas un contexte suffisant sur les règles du skill, et le surcoût de coordination annule tout bénéfice.
- **N'écris pas de script générateur Python.** Le templating et les calculs de coordonnées semblent utiles mais introduisent une couche d'indirection qui rend le débogage plus difficile. Du JSON fait main avec des IDs descriptifs est plus maintenable.

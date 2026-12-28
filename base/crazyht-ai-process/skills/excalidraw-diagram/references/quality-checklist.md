# Liste de contrôle qualité

Parcours-la avant de considérer un diagramme comme terminé.

## Profondeur & preuves (à vérifier en premier pour les diagrammes techniques)
1. **Recherche effectuée** : As-tu cherché les vraies spécifications, formats, noms d'événements ?
2. **Artefacts de preuve** : Y a-t-il des extraits de code, des exemples JSON ou de vraies données ?
3. **Multi-zoom** : Le diagramme a-t-il un flux de synthèse + des limites de section + du détail ?
4. **Concret plutôt qu'abstrait** : Du vrai contenu est-il montré, et pas juste des boîtes étiquetées ?
5. **Valeur éducative** : Quelqu'un pourrait-il apprendre quelque chose de concret à partir de ce diagramme ?

## Conceptuel
6. **Isomorphisme** : Chaque structure visuelle reflète-t-elle le comportement de son concept ?
7. **Argument** : Le diagramme MONTRE-t-il quelque chose que le texte seul ne pourrait pas ?
8. **Variété** : Chaque concept majeur utilise-t-il un pattern visuel différent ?
9. **Pas de conteneurs uniformes** : As-tu évité les grilles de cartes et les boîtes identiques ?

## Discipline des conteneurs
10. **Conteneurs minimaux** : Un élément encadré pourrait-il fonctionner comme texte libre à la place ?
11. **Lignes comme structure** : Les patterns d'arbre/frise chronologique utilisent-ils des lignes + texte plutôt que des boîtes ?
12. **Hiérarchie typographique** : La taille et la couleur de police créent-elles une hiérarchie visuelle (réduisant le besoin de boîtes) ?

## Structurel
13. **Connexions** : Chaque relation a une flèche ou une ligne
14. **Flux** : Chemin visuel clair que l'œil peut suivre
15. **Hiérarchie** : Les éléments importants sont plus grands / plus isolés

## Technique
16. **Texte propre** : `text` ne contient que des mots lisibles
17. **Police** : `fontFamily: 3`
18. **Rugosité** : `roughness: 0` pour un rendu net/moderne (sauf si un style dessiné à la main est demandé)
19. **Opacité** : `opacity: 100` pour tous les éléments (pas de transparence)
20. **Ratio de conteneurs** : moins de 30 % des éléments de texte devraient être à l'intérieur de conteneurs

## Validation visuelle (rendu requis)
21. **Rendu en PNG** : Le diagramme a été rendu et inspecté visuellement
22. **Pas de débordement de texte** : Tout le texte tient dans son conteneur
23. **Pas d'éléments qui se chevauchent** : Les formes et le texte ne se chevauchent pas involontairement
24. **Espacement régulier** : Les éléments similaires ont un espacement cohérent
25. **Les flèches arrivent correctement** : Les flèches se connectent aux éléments visés sans en croiser d'autres
26. **Lisible à la taille d'export** : Le texte est lisible dans le PNG rendu
27. **Composition équilibrée** : Pas de grands vides ni de zones surchargées

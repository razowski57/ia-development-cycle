# Rendu & validation (OBLIGATOIRE)

Tu ne peux pas juger un diagramme à partir du seul JSON. Après avoir généré ou modifié le JSON Excalidraw, tu DOIS le rendre en PNG, regarder l'image, et corriger ce que tu vois — en boucle jusqu'à ce que ce soit bon. C'est une partie essentielle du flux de travail, pas une vérification finale.

## Comment faire le rendu

```bash
cd .claude/skills/excalidraw-diagram/references && uv run python render_excalidraw.py <path-to-file.excalidraw>
```

Cela produit un PNG à côté du fichier `.excalidraw`. Utilise ensuite l'**outil Read** sur le PNG pour réellement le visualiser.

## La boucle

Après avoir généré le JSON initial, exécute ce cycle :

**1. Rendre & visualiser** — Lance le script de rendu, puis Read le PNG.

**2. Vérifier par rapport à ta vision d'origine** — Avant de chercher des bugs, compare le résultat rendu à ce que tu as conçu lors des étapes de planification. Demande-toi :
- La structure visuelle correspond-elle à la structure conceptuelle que tu avais planifiée ?
- Chaque section utilise-t-elle le pattern que tu avais prévu (fan-out, convergence, timeline, etc.) ?
- L'œil parcourt-il le diagramme dans l'ordre que tu avais conçu ?
- La hiérarchie visuelle est-elle correcte — éléments héros dominants, éléments de support plus petits ?
- Pour les diagrammes techniques : les artefacts de preuve (extraits de code, exemples de données) sont-ils lisibles et bien placés ?

**3. Rechercher les défauts visuels :**
- Texte coupé par son conteneur ou qui en déborde
- Texte ou formes qui chevauchent d'autres éléments
- Flèches qui traversent des éléments au lieu de les contourner
- Flèches qui arrivent sur le mauvais élément ou pointent dans le vide
- Libellés flottant de manière ambiguë (pas clairement rattachés à ce qu'ils décrivent)
- Espacement irrégulier entre des éléments qui devraient être espacés régulièrement
- Sections avec trop d'espace blanc à côté de sections trop serrées
- Texte trop petit pour être lu à la taille du rendu
- Composition globale qui semble déséquilibrée ou bancale

**4. Corriger** — Modifie le JSON pour traiter tout ce que tu as trouvé. Corrections fréquentes :
- Élargir les conteneurs quand le texte est coupé
- Ajuster les coordonnées `x`/`y` pour corriger l'espacement et l'alignement
- Ajouter des points de passage intermédiaires aux tableaux `points` des flèches pour contourner les éléments
- Repositionner les libellés plus près de l'élément qu'ils décrivent
- Redimensionner les éléments pour rééquilibrer le poids visuel entre les sections

**5. Re-rendre & re-visualiser** — Relance le script de rendu et Read le nouveau PNG.

**6. Répéter** — Continue à boucler jusqu'à ce que le diagramme passe à la fois la vérification de vision (étape 2) et la vérification des défauts (étape 3). Cela prend généralement 2 à 4 itérations. Ne t'arrête pas après une seule passe juste parce qu'il n'y a pas de bug critique — si la composition peut être meilleure, améliore-la.

## Quand s'arrêter

La boucle est terminée quand :
- Le diagramme rendu correspond à la conception conceptuelle de tes étapes de planification
- Aucun texte n'est coupé, ne se chevauche ou n'est illisible
- Les flèches sont tracées proprement et se connectent aux bons éléments
- L'espacement est cohérent et la composition est équilibrée
- Tu serais à l'aise de le montrer à quelqu'un sans réserves

## Configuration initiale

Si le script de rendu n'a pas encore été configuré :
```bash
cd .claude/skills/excalidraw-diagram/references
uv sync
uv run playwright install chromium
```

# Palette de couleurs & style de marque

**Ceci est la source unique de vérité pour toutes les couleurs et tous les styles propres à la marque.** Pour personnaliser les diagrammes selon ta propre marque, modifie ce fichier — tout le reste du skill est universel.

---

## Couleurs des formes (sémantiques)

Les couleurs encodent une signification, pas une décoration. Chaque finalité sémantique a une paire remplissage/contour.

| Finalité sémantique | Remplissage | Contour |
|------------------|------|--------|
| Primaire/Neutre | `#3b82f6` | `#1e3a5f` |
| Secondaire | `#60a5fa` | `#1e3a5f` |
| Tertiaire | `#93c5fd` | `#1e3a5f` |
| Départ/Déclencheur | `#fed7aa` | `#c2410c` |
| Fin/Succès | `#a7f3d0` | `#047857` |
| Avertissement/Réinitialisation | `#fee2e2` | `#dc2626` |
| Décision | `#fef3c7` | `#b45309` |
| IA/LLM | `#ddd6fe` | `#6d28d9` |
| Inactif/Désactivé | `#dbeafe` | `#1e40af` (utilise un contour en pointillés) |
| Erreur | `#fecaca` | `#b91c1c` |

**Règle** : associe toujours un contour plus foncé à un remplissage plus clair pour le contraste.

---

## Couleurs du texte (hiérarchie)

Utilise la couleur sur le texte libre pour créer une hiérarchie visuelle sans conteneurs.

| Niveau | Couleur | À utiliser pour |
|-------|-------|---------|
| Titre | `#1e40af` | Titres de section, libellés majeurs |
| Sous-titre | `#3b82f6` | Sous-titres, libellés secondaires |
| Corps/Détail | `#64748b` | Descriptions, annotations, métadonnées |
| Sur remplissages clairs | `#374151` | Texte à l'intérieur de formes claires |
| Sur remplissages foncés | `#ffffff` | Texte à l'intérieur de formes foncées |

---

## Couleurs des artefacts de preuve

Utilisées pour les extraits de code, les exemples de données et autres preuves concrètes au sein des diagrammes techniques.

| Artefact | Arrière-plan | Couleur du texte |
|----------|-----------|------------|
| Extrait de code | `#1e293b` | Coloration syntaxique (adaptée au langage) |
| Exemple JSON/données | `#1e293b` | `#22c55e` (vert) |

---

## Couleurs par défaut des contours et lignes

| Élément | Couleur |
|---------|-------|
| Flèches | Utilise la couleur de contour de la finalité sémantique de l'élément source |
| Lignes structurelles (séparateurs, arbres, frises chronologiques) | Contour primaire (`#1e3a5f`) ou Ardoise (`#64748b`) |
| Points marqueurs (remplissage + contour) | Remplissage primaire (`#3b82f6`) |

---

## Arrière-plan

| Propriété | Valeur |
|----------|-------|
| Arrière-plan du canevas | `#ffffff` |

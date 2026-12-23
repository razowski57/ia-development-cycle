---
name: shared-diagram-style
description: Canon visuel commun à tous les diagrammes (Mermaid, ERD, C4, Excalidraw) — palette sémantique, formes par sens, libellés, légende, contraste/accessibilité. Utilise ce skill dès que tu produis un diagramme, pour un style cohérent et lisible. Se déclenche pour "style de diagramme", "palette", "couleur de diagramme", "légende", "lisibilité diagramme".
---

# Diagram Style — Canon visuel commun

Skill **composant** : la source unique du style pour **tous** les skills de diagramme
(`mermaid-diagram`, `mermaid-erd`, `c4-diagram`, `excalidraw-diagram`). Un seul style = des
diagrammes cohérents entre eux dans un même document. Le *comment dessiner* (syntaxe, layout)
vit dans chaque skill de type ; *à quoi ça doit ressembler* vit ici.

## Principe : un diagramme **argumente**, il n'**affiche** pas

Un diagramme n'est pas du texte mis en forme : c'est un **argument visuel** — la structure
*porte* le sens. Deux tests avant de livrer :

- **Test d'isomorphisme** : si tu effaces tout le texte, la structure seule communique-t-elle
  encore l'idée ? Sinon, redessine.
- **Test pédagogique** : quelqu'un apprend-il quelque chose de concret, ou ne fait-il que lire
  des boîtes étiquetées ? Un bon diagramme **enseigne** (formats réels, noms d'événements concrets).

## Palette sémantique

La **couleur porte une catégorie**, jamais de la décoration. Même catégorie = même couleur dans
tout le document. Palette de base (fond / trait) :

| Catégorie | Fill | Stroke | Usage |
|---|---|---|---|
| Métier / cœur de domaine | `#dbeafe` | `#1e40af` | Entités, agrégats, services métier |
| Référence / données stables | `#d1fae5` | `#047857` | Tables de référence, config |
| Technique / infrastructure | `#ede9fe` | `#6d28d9` | Infra, plomberie, adaptateurs |
| Jointure / liaison | `#f3f4f6` | `#6b7280` (pointillé) | Tables de jointure, liens faibles |
| Acteur / externe | `#fef9c3` | `#854d0e` | Personnes, systèmes tiers, hors périmètre |
| Frontière / boundary | `#f8fafc` | `#475569` | Groupes, contextes, couches |
| Mise en évidence | `#fee2e2` | `#991b1b` | Le point qui compte, le risque, le chemin critique |

*(Cohérent avec la palette `mermaid-erd` et les diagrammes de l'archi.)*

## Formes = sens

La **forme porte un rôle** (Mermaid / général) :

| Forme | Sens |
|---|---|
| Rectangle | Process / composant / entité |
| Losange | Décision / branchement |
| Stadium (`([ ])`) | Début/fin, ou acteur/système externe |
| Cylindre (`[( )]`) | Magasin de données (DB, cache, file) |
| Sous-graphe / boundary | Regroupement (couche, contexte, module) |

## Libellés

- **Nœud** : un nom, pas une phrase. Le nom du domaine (langage ubiquitaire), pas un synonyme.
- **Arête** : l'**intention**, pas un verbe nu — « Lit/écrit les commandes via HTTP », pas « utilise ».
  Court ; si tu as besoin d'une phrase, c'est que le diagramme manque un nœud intermédiaire.

## Légende & accessibilité

- **Légende obligatoire dès que ≥ 2 catégories de couleur** sont employées — sinon le lecteur devine.
- **La couleur ne porte jamais l'info seule** (daltonisme) : double-code par forme, libellé ou trait.
- **Contraste** texte/fond suffisant ; vérifie sur l'image rendue à sa taille réelle, pas dans l'éditeur.

## Red flags (t'arrêter et reprendre le style)

- Des couleurs **décoratives** (deux entités métier de couleurs différentes sans raison).
- Une même catégorie peinte de deux couleurs selon le diagramme du même document.
- Des couleurs employées **sans légende**.
- L'info portée **uniquement par la couleur** (illisible en niveaux de gris / daltonien).
- Un libellé d'arête qui est une phrase, ou un verbe nu (« utilise », « appelle »).

## Vérification (avant de livrer le diagramme)

1. **Test d'isomorphisme** et **test pédagogique** passés.
2. Palette **sémantique et cohérente** dans tout le document ; légende présente si ≥ 2 catégories.
3. Contraste vérifié **sur l'image rendue** à sa taille réelle.
4. Libellés : noms du langage ubiquitaire, arêtes = intention. Ce qui n'a pas pu être rendu
   lisible est signalé explicitement — pas de diagramme « à peu près » livré en silence.

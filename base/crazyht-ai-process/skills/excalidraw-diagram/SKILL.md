---
name: excalidraw-diagram
description: Crée des fichiers JSON de diagramme Excalidraw qui construisent un argument visuel. À utiliser quand l'utilisateur veut visualiser des flux de travail, des architectures ou des concepts.
---

# Créateur de diagrammes Excalidraw

Génère des fichiers JSON `.excalidraw` qui **argumentent visuellement**, et ne se contentent pas d'afficher de l'information.

**Mise en place :** Si l'utilisateur te demande de configurer ce skill (moteur de rendu, dépendances, etc.), consulte `README.md` pour les instructions.

## Personnalisation

**Toutes les couleurs et les styles propres à la marque vivent dans un seul fichier :** `references/color-palette.md`. Lis-le avant de générer le moindre diagramme et utilise-le comme source unique de vérité pour tous les choix de couleur — remplissages de formes, contours, couleurs de texte, arrière-plans des artefacts de preuve, tout.

Pour que ce skill produise des diagrammes dans le style de ta propre marque, modifie `color-palette.md`. Tout le reste de ce fichier est une méthodologie de conception universelle et les bonnes pratiques d'Excalidraw.

---

## Philosophie fondamentale

**Les diagrammes doivent ARGUMENTER, pas AFFICHER.**

Un diagramme n'est pas du texte mis en forme. C'est un argument visuel qui montre des relations, une causalité et un flux que les mots seuls ne peuvent exprimer. La forme devrait ÊTRE le sens.

**Le test d'isomorphisme** : Si tu retirais tout le texte, la structure seule communiquerait-elle le concept ? Si non, refais la conception.

**Le test pédagogique** : Quelqu'un pourrait-il apprendre quelque chose de concret à partir de ce diagramme, ou ne fait-il qu'étiqueter des boîtes ? Un bon diagramme enseigne — il montre des formats réels, de vrais noms d'événements, des exemples concrets.

---

## Évaluation de la profondeur (à faire en premier)

Avant de concevoir, détermine le niveau de détail dont ce diagramme a besoin :

### Diagrammes simples/conceptuels
Utilise des formes abstraites quand :
- Tu expliques un modèle mental ou une philosophie
- Le public n'a pas besoin de spécificités techniques
- Le concept EST l'abstraction (ex. « séparation des préoccupations »)

### Diagrammes complets/techniques
Utilise des exemples concrets quand :
- Tu schématises un système, un protocole ou une architecture réels
- Le diagramme servira à enseigner ou expliquer (ex. vidéo YouTube)
- Le public a besoin de comprendre à quoi les choses ressemblent réellement
- Tu montres comment plusieurs technologies s'intègrent

**Pour les diagrammes techniques, tu DOIS inclure des artefacts de preuve** (voir ci-dessous).

---

## Impératif de recherche (pour les diagrammes techniques)

**Avant de dessiner quoi que ce soit de technique, recherche les spécifications réelles.**

Si tu schématises un protocole, une API ou un framework :
1. Cherche les vrais formats JSON/de données
2. Trouve les vrais noms d'événements, noms de méthodes ou points de terminaison d'API
3. Comprends comment les pièces se connectent réellement
4. Utilise une terminologie réelle, pas des espaces réservés génériques

Mauvais : « Protocol » → « Frontend »
Bon : « AG-UI streams events (RUN_STARTED, STATE_DELTA, A2UI_UPDATE) » → « CopilotKit renders via createA2UIMessageRenderer() »

**La recherche rend les diagrammes exacts ET éducatifs.**

---

## Artefacts de preuve

Les artefacts de preuve sont des exemples concrets qui prouvent que ton diagramme est exact et aident les spectateurs à apprendre. Inclus-les dans les diagrammes techniques.

**Types d'artefacts de preuve** (choisis ce qui est pertinent pour ton diagramme) :

| Type d'artefact | Quand l'utiliser | Comment le rendre |
|---------------|-------------|---------------|
| **Extraits de code** | API, intégrations, détails d'implémentation | Rectangle foncé + texte à coloration syntaxique (voir la palette de couleurs pour les couleurs des artefacts de preuve) |
| **Exemples de données/JSON** | Formats de données, schémas, charges utiles | Rectangle foncé + texte coloré (voir la palette de couleurs) |
| **Séquences d'événements/étapes** | Protocoles, flux de travail, cycles de vie | Pattern de frise chronologique (ligne + points + libellés) |
| **Maquettes d'UI** | Montrer la sortie/les résultats réels | Rectangles imbriqués imitant une vraie UI |
| **Contenu d'entrée réel** | Montrer ce qui ENTRE dans un système | Rectangle avec un contenu d'exemple visible |
| **Noms d'API/de méthodes** | Vrais appels de fonctions, points de terminaison | Utilise les vrais noms de la doc, pas des espaces réservés |

**Exemple** : Pour un diagramme sur un protocole de streaming, tu pourrais montrer :
- Les vrais noms d'événements de la spec (pas juste « Event 1 », « Event 2 »)
- Un extrait de code montrant comment se connecter
- À quoi ressemblent réellement les données diffusées

**Exemple** : Pour un diagramme sur un pipeline de transformation de données :
- Montre des données d'entrée d'exemple (format réel, pas « Input »)
- Montre des données de sortie d'exemple (format réel, pas « Output »)
- Montre les états intermédiaires si pertinent

Le principe clé : **montre à quoi les choses ressemblent réellement**, pas juste comment elles s'appellent.

---

## Architecture multi-zoom

Les diagrammes complets fonctionnent simultanément à plusieurs niveaux de zoom. Pense-y comme à une carte qui montre à la fois les frontières du pays ET les noms des rues.

### Niveau 1 : flux de synthèse
Une vue d'ensemble simplifiée montrant le pipeline ou le processus complet en un coup d'œil. Souvent placée en haut ou en bas du diagramme.

*Exemple* : `Input → Processing → Output` ou `Client → Server → Database`

### Niveau 2 : limites de section
Des régions étiquetées qui regroupent des composants liés. Elles créent des « pièces » visuelles qui aident les spectateurs à comprendre ce qui va ensemble.

*Exemple* : Regroupement par responsabilité (Backend / Frontend), par phase (Setup / Execution / Cleanup), ou par équipe (User / System / External)

### Niveau 3 : détail à l'intérieur des sections
Artefacts de preuve, extraits de code et exemples concrets au sein de chaque section. C'est là que réside la valeur éducative.

*Exemple* : À l'intérieur d'une section « Backend », tu pourrais montrer le vrai format de réponse de l'API, pas juste une boîte étiquetée « API Response »

**Pour les diagrammes complets, vise à inclure les trois niveaux.** La synthèse donne le contexte, les sections organisent, et les détails enseignent.

### Mauvais vs Bon

| Mauvais (Afficher) | Bon (Argumenter) |
|------------------|----------------|
| 5 boîtes identiques avec des libellés | Chaque concept a une forme qui reflète son comportement |
| Mise en page en grille de cartes | La structure visuelle correspond à la structure conceptuelle |
| Icônes décorant du texte | Des formes qui SONT le sens |
| Le même conteneur pour tout | Un vocabulaire visuel distinct par concept |
| Tout dans une boîte | Texte libre avec des conteneurs sélectifs |

### Simple vs Complet (sache lequel il te faut)

| Diagramme simple | Diagramme complet |
|----------------|----------------------|
| Libellés génériques : « Input » → « Process » → « Output » | Spécifique : montre à quoi l'entrée/la sortie ressemblent réellement |
| Boîtes nommées : « API », « Database », « Client » | Boîtes nommées + exemples de vraies requêtes/réponses |
| Libellé « Events » ou « Messages » | Frise chronologique avec de vrais noms d'événements/messages de la spec |
| Rectangle « UI » ou « Dashboard » | Maquette montrant de vrais éléments et contenus d'UI |
| ~30 secondes pour expliquer | ~2-3 minutes de contenu pédagogique |
| Le spectateur apprend la structure | Le spectateur apprend la structure ET les détails |

**Les diagrammes simples** conviennent aux concepts abstraits, aux aperçus rapides, ou quand le public connaît déjà les détails. **Les diagrammes complets** sont nécessaires pour les architectures techniques, les tutoriels, le contenu éducatif, ou quand tu veux que le diagramme lui-même enseigne.

---

## Conteneur vs. Texte libre

**Tous les morceaux de texte n'ont pas besoin d'une forme autour.** Par défaut, utilise du texte libre. Ajoute des conteneurs seulement quand ils servent un but.

| Utilise un conteneur quand... | Utilise du texte libre quand... |
|------------------------|-------------------------------|
| C'est le point focal d'une section | C'est un libellé ou une description |
| Il a besoin d'un regroupement visuel avec d'autres éléments | C'est un détail de support ou une métadonnée |
| Des flèches doivent s'y connecter | Il décrit quelque chose à proximité |
| La forme elle-même porte un sens (losange de décision, etc.) | La typographie seule crée une hiérarchie suffisante |
| Il représente une « chose » distincte dans le système | C'est un titre de section, un sous-titre ou une annotation |

**La typographie comme hiérarchie** : Utilise la taille, la graisse et la couleur de police pour créer une hiérarchie visuelle sans boîtes. Un titre de 28px n'a pas besoin d'un rectangle autour de lui.

**Le test du conteneur** : Pour chaque élément encadré, demande « Est-ce que ça marcherait comme texte libre ? » Si oui, retire le conteneur.

---

## Processus de conception (à faire AVANT de générer le JSON)

### Étape 0 : évaluer la profondeur requise
Avant tout, détermine si cela doit être :
- **Simple/conceptuel** : Formes abstraites, libellés, relations (modèles mentaux, philosophies)
- **Complet/technique** : Exemples concrets, extraits de code, vraies données (systèmes, architectures, tutoriels)

**Si complet** : Fais d'abord la recherche. Cherche les vraies specs, formats, noms d'événements, API.

### Étape 1 : comprendre en profondeur
Lis le contenu. Pour chaque concept, demande :
- Que **FAIT** ce concept ? (pas ce qu'il EST)
- Quelles relations existent entre les concepts ?
- Quelle est la transformation ou le flux central ?
- **Que faudrait-il VOIR à quelqu'un pour comprendre ceci ?** (pas juste lire à ce sujet)

### Étape 2 : associer les concepts aux patterns
Pour chaque concept, trouve le pattern visuel qui reflète son comportement :

| Si le concept... | Utilise ce pattern |
|-------------------|------------------|
| Engendre plusieurs sorties | **Fan-out** (flèches radiales depuis le centre) |
| Combine des entrées en une seule | **Convergence** (entonnoir, flèches qui fusionnent) |
| A une hiérarchie/imbrication | **Tree** (lignes + texte libre) |
| Est une séquence d'étapes | **Timeline** (ligne + points + libellés en texte libre) |
| Boucle ou s'améliore en continu | **Spiral/Cycle** (flèche revenant au départ) |
| Est un état ou un contexte abstrait | **Cloud** (ellipses qui se chevauchent) |
| Transforme une entrée en sortie | **Assembly line** (avant → traitement → après) |
| Compare deux choses | **Side-by-side** (parallèle avec contraste) |
| Sépare en phases | **Gap/Break** (séparation visuelle entre sections) |

### Étape 3 : assurer la variété
Pour les diagrammes multi-concepts : **chaque concept majeur doit utiliser un pattern visuel différent**. Pas de cartes ni de grilles uniformes.

### Étape 4 : esquisser le flux
Avant le JSON, trace mentalement la façon dont l'œil se déplace à travers le diagramme. Il doit y avoir une histoire visuelle claire.

### Étape 5 : générer le JSON
Crée seulement maintenant les éléments Excalidraw. Pour les diagrammes complets/techniques, construis section par section — voir `references/large-diagrams.md`.

### Étape 6 : rendre & valider (OBLIGATOIRE)
Après avoir généré le JSON, tu DOIS exécuter la boucle rendre-visualiser-corriger jusqu'à ce que le diagramme soit correct. Ce n'est pas optionnel — voir `references/render-and-validate.md` pour le processus complet.

---

## Stratégie pour les diagrammes volumineux / complets

**Pour les diagrammes complets ou techniques, tu DOIS construire le JSON une section à la fois** — ne génère jamais le fichier entier en une seule passe (tu atteindrais la limite d'environ 32k tokens de sortie et produirais un JSON tronqué, et la qualité en pâtit). Utilise des IDs descriptifs sous forme de chaînes, espace les graines par section, et garde les liaisons entre sections synchronisées au fur et à mesure.

**Voir `references/large-diagrams.md` pour le flux de travail complet section par section, les limites de section, et ce qu'il NE faut PAS faire.**

---

## Bibliothèque de patterns visuels

Associe chaque concept au pattern visuel qui reflète son comportement (Éventail, Convergence, Arbre, Spirale/Cycle, Nuage, Chaîne de montage, Côte à côte, Écart/Rupture, Les lignes comme structure). Pour les diagrammes multi-concepts, utilise un pattern différent par concept — pas de cartes ni de grilles uniformes.

**Voir `references/visual-patterns.md` pour la bibliothèque complète avec les esquisses ASCII et quand utiliser chacun.**

---

## Sens des formes

Choisis la forme selon ce qu'elle représente — ou n'utilise aucune forme du tout :

| Type de concept | Forme | Pourquoi |
|--------------|-------|-----|
| Libellés, descriptions, détails | **aucune** (texte libre) | La typographie crée la hiérarchie |
| Titres de section, annotations | **aucune** (texte libre) | La taille/graisse de police suffit |
| Marqueurs sur une frise chronologique | petit `ellipse` (10-20px) | Ancre visuelle, pas conteneur |
| Départ, déclencheur, entrée | `ellipse` | Doux, semblable à une origine |
| Fin, sortie, résultat | `ellipse` | Achèvement, destination |
| Décision, condition | `diamond` | Symbole de décision classique |
| Processus, action, étape | `rectangle` | Action contenue |
| État abstrait, contexte | `ellipse` qui se chevauchent | Flou, semblable à un nuage |
| Nœud de hiérarchie | lignes + texte (pas de boîtes) | Structure par les lignes |

**Règle** : Par défaut, pas de conteneur. Ajoute des formes seulement quand elles portent un sens. Vise moins de 30 % des éléments de texte à l'intérieur de conteneurs.

---

## La couleur comme sens

Les couleurs encodent de l'information, pas de la décoration. Chaque choix de couleur devrait provenir de `references/color-palette.md` — les couleurs sémantiques des formes, les couleurs de hiérarchie du texte et les couleurs des artefacts de preuve y sont toutes définies.

**Principes clés :**
- Chaque finalité sémantique (départ, fin, décision, IA, erreur, etc.) a une paire remplissage/contour spécifique
- Le texte libre utilise la couleur pour la hiérarchie (titres, sous-titres, détails — chacun à un niveau différent)
- Les artefacts de preuve (extraits de code, exemples JSON) utilisent leur propre schéma d'arrière-plan foncé + texte coloré
- Associe toujours un contour plus foncé à un remplissage plus clair pour le contraste

**N'invente pas de nouvelles couleurs.** Si un concept ne correspond à aucune catégorie sémantique existante, utilise Primaire/Neutre ou Secondaire.

---

## Esthétique moderne

Pour des diagrammes nets et professionnels :

### Rugosité
- `roughness: 0` — Bords nets et précis. À utiliser pour les diagrammes modernes/techniques.
- `roughness: 1` — Aspect dessiné à la main, organique. À utiliser pour les diagrammes de brainstorming/informels.

**Par défaut 0** pour la plupart des cas d'usage professionnels.

### Largeur du contour
- `strokeWidth: 1` — Fin, élégant. Bon pour les lignes, séparateurs, connexions subtiles.
- `strokeWidth: 2` — Standard. Bon pour les formes et les flèches principales.
- `strokeWidth: 3` — Gras. À utiliser avec parcimonie pour l'emphase (ligne de flux principale, connexions clés).

### Opacité
**Utilise toujours `opacity: 100` pour tous les éléments.** Utilise la couleur, la taille et la largeur de contour pour créer une hiérarchie plutôt que la transparence.

### Petits marqueurs plutôt que des formes
Au lieu de formes complètes, utilise de petits points (ellipses de 10-20px) comme :
- Marqueurs de frise chronologique
- Puces
- Nœuds de connexion
- Ancres visuelles pour le texte libre

---

## Principes de mise en page

### Hiérarchie par l'échelle
- **Héros** : 300×150 - ancre visuelle, le plus important
- **Primaire** : 180×90
- **Secondaire** : 120×60
- **Petit** : 60×40

### Espace blanc = importance
L'élément le plus important a le plus d'espace vide autour de lui (200px+).

### Direction du flux
Guide l'œil : typiquement de gauche→droite ou de haut→bas pour les séquences, radial pour le hub-and-spoke.

### Connexions requises
La position seule ne montre pas les relations. Si A est en relation avec B, il doit y avoir une flèche.

---

## Règles de texte

**CRITIQUE** : La propriété JSON `text` ne contient QUE des mots lisibles.

```json
{
  "id": "myElement1",
  "text": "Start",
  "originalText": "Start"
}
```

Réglages : `fontSize: 16`, `fontFamily: 3`, `textAlign: "center"`, `verticalAlign: "middle"`

---

## Structure JSON

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [...],
  "appState": {
    "viewBackgroundColor": "#ffffff",
    "gridSize": 20
  },
  "files": {}
}
```

## Modèles d'éléments

Voir `references/element-templates.md` pour des modèles JSON à copier-coller pour chaque type d'élément (texte, ligne, point, rectangle, flèche). Tire les couleurs de `references/color-palette.md` selon la finalité sémantique de chaque élément.

---

## Rendu & validation (OBLIGATOIRE)

Tu ne peux pas juger un diagramme à partir du seul JSON. Après avoir généré ou modifié le JSON, tu DOIS le rendre en PNG, ouvrir le fichier PNG rendu avec l'outil Read, et corriger ce que tu vois — en boucle (généralement 2-4 itérations) jusqu'à ce que ce soit bon. Rendu rapide :

```bash
cd .claude/skills/excalidraw-diagram/references && uv run python render_excalidraw.py <path-to-file.excalidraw>
```

**Voir `references/render-and-validate.md` pour la boucle complète rendre-visualiser-corriger, la liste de contrôle des défauts, quand s'arrêter, et la configuration initiale.**

---

## Liste de contrôle qualité

Avant de considérer un diagramme comme terminé, parcours la liste de contrôle en 27 points couvrant la profondeur & les preuves, la solidité conceptuelle, la discipline des conteneurs, la structure, les réglages techniques et la validation du visuel rendu.

**Voir `references/quality-checklist.md` pour la liste de contrôle complète.**

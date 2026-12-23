---
name: mermaid-erd
description: Générer des diagrammes MCD (Modèle Conceptuel de Données) en syntaxe Mermaid erDiagram avec export PNG. Utilise ce skill quand l'utilisateur veut créer un MCD, documenter un schéma de base de données, visualiser les relations entre entités, ou générer un ERD. Se déclenche aussi pour "MCD", "ERD", "diagramme entité-relation", "schéma de données", "modèle de données", "relations entre tables".
---

# Mermaid ERD — Modèle Conceptuel de Données

Skill spécialisé dans la génération de diagrammes entité-relation (MCD/ERD) en syntaxe Mermaid.

## Nommage des tables

Les noms de tables incluent le **schéma** avec un ID interne et un display name :

- **ID interne** : `SCHEMA_Table` (utilisé pour relations, styles, refs FK)
- **Display** : `["schema.Table"]` (affiché dans le diagramme avec un point)

```
SCHEMA_Table["schema.Table"] {
  ...
}
```

| Schéma | ID interne | Display | Exemple |
|--------|-----------|---------|---------|
| KYC Campaigns | `KYC_Campaign` | `["kyc.Campaign"]` | `KYC_Campaign["kyc.Campaign"]` |
| Referentials | `REF_Country` | `["ref.Country"]` | `REF_Country["ref.Country"]` |
| Security | `SEC_User` | `["sec.User"]` | `SEC_User["sec.User"]` |

> **Note** : Mermaid n'accepte pas le `.` dans les identifiants d'entités mais l'accepte dans les display names `["..."]`.

## Format des colonnes

L'ordre des colonnes dans chaque entité est **Name Type PK/FK Contrainte** :

```
SCHEMA_Table["schema.Table"] {
  Name Type PK/FK "RefContrainte"
}
```

Exemple :
```
KYC_Campaign["kyc.Campaign"] {
  Id Guid PK
  Name string
  StartDate DateTime "CK1"
  EndDate DateTime "CK1"
  CampaignTypeId Guid FK
}
```

> **Note** : Mermaid traite les tokens comme des colonnes d'affichage sans valider la sémantique. L'inversion Name/Type fonctionne.

## Catégories de tables

Chaque table est classée dans une catégorie avec un style visuel distinct :

| Catégorie | Style | Usage | Exemple |
|-----------|-------|-------|---------|
| **Métier** | Fond bleu clair, bordure bleue | Entités du domaine métier principal | Campaign, KycReview, Person |
| **Référence** | Fond vert clair, bordure verte | Données de référence, lookup tables | CampaignType, Country, Status |
| **Technique** | Fond violet clair, bordure violette | Tables d'infrastructure, audit, logging | AuditLog, Translation, OutboxMessage |
| **Jointure (n-n)** | Fond gris clair, bordure pointillée | Tables de liaison sans données propres | KycReviewTag, UserRole |

### Styles Mermaid

```
style {TableMetier} fill:#dbeafe,stroke:#1e40af,stroke-width:2px
style {TableReference} fill:#d1fae5,stroke:#047857,stroke-width:2px
style {TableTechnique} fill:#ede9fe,stroke:#6d28d9,stroke-width:2px
style {TableJointure} fill:#f3f4f6,stroke:#6b7280,stroke-width:1px,stroke-dasharray:5
```

## Annotations

### Clés

| Annotation | Position | Signification |
|------------|----------|---------------|
| `PK` | 3ème colonne | Primary Key |
| `FK` | 3ème colonne | Foreign Key |

### Contraintes numérotées (4ème colonne)

| Préfixe | Signification | Exemple |
|---------|---------------|---------|
| `UX{n}` | Unique index (multi-colonnes) | `"UX1"` |
| `IX{n}` | Index non-unique (multi-colonnes) | `"IX1"` |
| `CK{n}` | Check constraint | `"CK1"` |

Les contraintes multi-colonnes partagent le même numéro sur chaque colonne concernée.

## Relations

### Cardinalités

| Syntaxe | Signification |
|---------|---------------|
| `\|\|--\|\|` | One-to-one |
| `\|\|--o{` | One-to-many |
| `}o--\|\|` | Many-to-one |
| `}o--o{` | Many-to-many |

### Label avec FK

Le label de chaque relation inclut la FK entre parenthèses :

```
KYC_Campaign ||--o{ KYC_KycReview : "contient (CampaignId)"
KYC_KycReview ||--|| KYC_Person : "concerne (PersonId)"
```

Pour les tables de jointure n-n, le label peut être vide :

```
KYC_KycReview }o--o{ KYC_KycReviewTag : ""
KYC_KycReviewTag }o--|| REF_Tag : ""
```

## Tables masquées (filtrage par schéma)

L'utilisateur peut demander à ne pas afficher certaines catégories de tables (ex: "MCD KYC sans les tables de référence"). Dans ce cas :

1. **Ne pas afficher** les entités et relations du schéma masqué
2. **Garder les FK** qui pointent vers les tables masquées — afficher la cible dans la colonne commentaire
3. **Conserver les définitions** des tables masquées en **commentaire Mermaid** (`%%`) pour qu'un générateur de code puisse les exploiter

### Exemple : MCD KYC sans tables référentiel

```
erDiagram
  %% MCD: KYC Campaigns (sans tables référentiel)

  KYC_Campaign ||--o{ KYC_KycReview : "contient (CampaignId)"
  KYC_KycReview ||--|| KYC_Person : "concerne (PersonId)"

  %% --- Relations masquées (tables de référence) ---
  %% KYC_KycReview }o--|| REF_Team : "assigné à (TeamId)"
  %% KYC_Campaign }o--|| REF_CampaignType : "type (CampaignTypeId)"

  KYC_Campaign["kyc.Campaign"] {
    Id Guid PK
    Name string
    CampaignTypeId Guid FK "REF_CampaignType"
  }

  KYC_KycReview["kyc.KycReview"] {
    Id Guid PK
    CampaignId Guid FK "UX1"
    PersonId Guid FK "UX1"
    TeamId Guid FK "REF_Team"
  }

  KYC_Person["kyc.Person"] {
    Id Guid PK
    FirstName string
    LastName string
  }

  %% --- Tables de référence masquées (pour générateur) ---
  %% REF_Team["ref.Team"] {
  %%   Id Guid PK
  %%   Name string
  %% }
  %% REF_CampaignType["ref.CampaignType"] {
  %%   Id Guid PK
  %%   Name string
  %% }

  style KYC_Campaign fill:#dbeafe,stroke:#1e40af,stroke-width:2px
  style KYC_KycReview fill:#dbeafe,stroke:#1e40af,stroke-width:2px
  style KYC_Person fill:#dbeafe,stroke:#1e40af,stroke-width:2px
```

### Conventions de masquage

- Les FK vers des tables masquées affichent `"SCHEMA_Table"` dans la 4ème colonne (ID interne, pas le display name)
- Les relations masquées sont en commentaire `%%` avec la syntaxe Mermaid complète
- Les définitions complètes des tables masquées sont en commentaire `%%` en fin de fichier
- Un commentaire d'en-tête indique quelles catégories sont masquées

## Workflow

### Étape 1 — Identifier les entités

1. Lister toutes les entités du périmètre
2. Classer chaque entité par catégorie (métier, référence, technique, jointure)
3. Pour chaque entité, lister les colonnes avec leur type

### Étape 2 — Identifier les relations

1. Pour chaque FK, définir la relation avec sa cardinalité
2. Nommer la relation avec un verbe + la FK entre parenthèses
3. Identifier les tables de jointure pour les many-to-many

### Étape 3 — Identifier les contraintes

1. Lister les index uniques multi-colonnes → `UX{n}`
2. Lister les index non-uniques multi-colonnes → `IX{n}`
3. Lister les check constraints → `CK{n}`

### Étape 4 — Générer le Mermaid

1. Écrire les relations en premier
2. Puis les définitions d'entités avec colonnes
3. Puis les styles par catégorie
4. Rendre en PNG si demandé

### Étape 5 — Layout et export PNG

#### Choix du layout

Tester plusieurs layouts pour trouver le plus lisible. Générer l'image et vérifier visuellement à chaque fois :

```yaml
---
config:
  layout: elk
---
```

| Layout | Quand l'utiliser |
|--------|-----------------|
| `dagre` (défaut) | Diagrammes simples, peu d'entités |
| `elk` | Diagrammes complexes, meilleur routage des flèches, moins de croisements |

> **Note** : erDiagram n'a pas de direction manuelle (TB/LR). Le layout (dagre ou elk) gère le positionnement automatiquement.

> **Règle** : toujours générer le PNG et vérifier visuellement. Tester dagre et elk si le premier résultat est confus. Ne livrer que quand le diagramme est clair.

#### Export PNG

Backend unique : **Kroki en local** — MCP `kroki` si configuré, sinon appel HTTP direct sur le même
conteneur. Ne pas retomber sur `mermaid-cli` (motif détaillé dans `mermaid-diagram`).

```bash
curl -f -X POST --data-binary @{file}.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/png -o {file}.png

# MCD large (> 20 entités) — préférer SVG
curl -f -X POST --data-binary @{file}.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/svg -o {file}.svg
```

La taille se règle dans le **frontmatter** (`layout: elk` sur les gros MCD), que Kroki honore, et non
en option de ligne de commande.

> **Fond transparent** : le PNG sort sans fond opaque et Kroki n'offre aucune option pour le changer.
> L'aplatir sur blanc avec `mogrify`, la variante d'ImageMagick prévue pour l'écriture en place —
> `mogrify -background white -flatten {file}.png` — sans quoi le diagramme est illisible sur un
> lecteur en thème sombre.

Après le rendu, **ouvrir l'image et vérifier** que le texte est lisible. Si le diagramme est confus ou illisible, agir **sur la source** — basculer `layout: elk` dans le frontmatter, ou livrer le SVG (vectoriel, qui ne se dégrade pas au zoom) — et non sur une largeur de ligne de commande, qui n'existe plus avec Kroki.

## Output

### Fichier Markdown

```markdown
# MCD — {Nom du domaine}

## Contexte
{Ce que ce MCD représente.}

## Diagramme

(fichier .mmd intégré ou bloc mermaid)

## Légende des contraintes

| Ref | Table | Type | Colonnes | Nom | Description |
|-----|-------|------|----------|-----|-------------|
| UX1 | KycReview | Unique | (CampaignId, PersonId) | UX_KycReview_Campaign_Person | description |

## Légende des styles

| Couleur | Catégorie |
|---------|-----------|
| 🔵 Bleu | Tables métier |
| 🟢 Vert | Tables de référence |
| 🟣 Violet | Tables techniques |
| ⬜ Gris pointillé | Tables de jointure n-n |
```

| Élément | Détail |
|---------|--------|
| **Format** | `.mmd` (Mermaid) + `.md` (documentation) + `.png` (optionnel) |
| **Emplacement** | `docs/diagrams/{domain}-erd.mmd` + `.md` + `.png` |

## Source de données

Si le codebase est accessible, extraire le MCD depuis :
- Les entités dans `{Domain}.Domains/Entities/`
- Les configurations EF dans `{Domain}.Infrastructure/Data/Configurations/`
- Les StronglyTypedIds dans `Entities/Ids/`

## Références

- `references/style-guide.md` — codes couleur et conventions de style
- Canon visuel commun : **`shared-diagram-style`** (palette sémantique, légende, contraste) — la palette ci-dessus en est l'application aux ERD.

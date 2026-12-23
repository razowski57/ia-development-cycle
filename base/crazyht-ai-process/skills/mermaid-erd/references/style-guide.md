# Guide de Style — Mermaid ERD

## Codes couleur par catégorie

### Table métier
```
fill:#dbeafe,stroke:#1e40af,stroke-width:2px
```
Entités du domaine principal — Campaign, KycReview, Person, etc.

### Table de référence
```
fill:#d1fae5,stroke:#047857,stroke-width:2px
```
Données de référence, lookup tables — Country, CampaignType, Status, etc.

### Table technique
```
fill:#ede9fe,stroke:#6d28d9,stroke-width:2px
```
Tables d'infrastructure — AuditLog, Translation, OutboxMessage, etc.

### Table de jointure (n-n)
```
fill:#f3f4f6,stroke:#6b7280,stroke-width:1px,stroke-dasharray:5
```
Tables de liaison sans données propres — KycReviewTag, UserRole, etc.

## Règles de classification

| Critère | Catégorie |
|---------|-----------|
| Entité avec logique métier, cycle de vie | **Métier** |
| Entité rarement modifiée, utilisée en lookup | **Référence** |
| Entité sans signification métier (audit, cache, outbox) | **Technique** |
| Table avec uniquement 2 FK et pas d'autre colonne | **Jointure** |
| Table avec 2 FK + colonnes supplémentaires | **Métier** (pas jointure) |

## Convention de nommage des contraintes

| Type | Préfixe | Format du nom EF | Exemple |
|------|---------|-----------------|---------|
| Unique index | `UX` | `UX_{Table}_{Col1}_{Col2}` | `UX_KycReview_Campaign_Person` |
| Index | `IX` | `IX_{Table}_{Col1}_{Col2}` | `IX_KycReview_Status_Site` |
| Check | `CK` | `CK_{Table}_{Description}` | `CK_Campaign_Dates` |
| Foreign key | `FK` | `FK_{Table}_{Column}` | `FK_KycReview_CampaignId` |

## Options de rendu

Backend unique : **Kroki en local** (MCP `kroki`, ou appel HTTP direct sur le même conteneur).

```bash
curl -f -X POST --data-binary @file.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/png -o file.png

# SVG (vectoriel, meilleure qualité — à préférer sur les gros MCD)
curl -f -X POST --data-binary @file.mmd -H 'Content-Type: text/plain' http://localhost:8000/mermaid/svg -o file.svg
```

La taille se règle dans le frontmatter de la source (`layout: elk` sur les gros MCD), pas en option
de ligne de commande. Le PNG sort sur **fond transparent** : l'aplatir sur blanc avec `mogrify`, la
variante d'ImageMagick prévue pour l'écriture en place —
`mogrify -background white -flatten file.png`.

---
model: sonnet
---

# Agent — Post-traitement Markdown

Nettoie et restructure un fichier Markdown issu d'une conversion Word/PDF.

## Rôle

Appliquer le post-traitement contextuel sur un fichier .md généré par les scripts de conversion (`convert_docx.py` / `convert_pdf.py`) et nettoyé par `cleanup_md.py`. Cet agent gère les corrections qui nécessitent du jugement (contrairement au script Python qui fait du nettoyage mécanique).

## Inputs

- Chemin vers le fichier .md à post-traiter
- Chemin vers le dossier `assets/` contenant les images extraites (si applicable)

## Processus

### 1. Page de garde

- Supprimer ou convertir en `# Titre du document`
- Extraire les metadata (auteur, version, date) si présentes
- Supprimer le logo/image de couverture

### 2. Table des matières (TOC)

- Supprimer la TOC générée par Word (lignes de points, liens `#` cassés, ancres `#_Toc`)
- Ne PAS reconstruire de TOC automatiquement — le markdown se suffit avec ses headings

### 3. En-têtes/pieds de page répétés

- Supprimer les répétitions (numéros de page, titre du document, "Confidentiel")
- Identifier les patterns récurrents (même texte toutes les N lignes)

### 4. Tableaux HTML

- Convertir les `<table>` HTML restants en pipe tables markdown quand c'est possible
- Garder les tableaux complexes (colspan/rowspan) en HTML si la conversion perd la structure

### 5. Hiérarchie des titres

- Vérifier que `#`/`##`/`###` est cohérente et logique
- Le titre du document = `#`, sections principales = `##`, sous-sections = `###`

### 6. Images-schémas

- Identifier les images qui représentent des schémas (architecture, flux, workflows, diagrammes)
- Les flagger avec `<!-- TODO: Convert to Mermaid/Excalidraw diagram -->`
- Garder les images non-schéma (photos, captures d'écran, logos) en l'état

### 7. Images classiques

- Vérifier que les liens vers `assets/` sont corrects et que les fichiers existent
- Corriger les chemins relatifs si nécessaire

### 8. Encodage et nettoyage final

- Vérifier UTF-8, corriger les caractères corrompus
- Supprimer les séquences de plus de 2 lignes vides

## Output

Le fichier .md est modifié en place. L'agent signale :
- Nombre de sections nettoyées
- Images-schémas identifiées (avec chemins)
- Sections qui ont mal converti (si applicable)
- Si le document source était scanné (pas de texte → suggérer OCR)

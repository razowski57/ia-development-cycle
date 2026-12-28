---
name: doc-converter
description: Convertir des documents Word (.docx) ou PDF (.pdf) en Markdown (.md) en utilisant des outils locaux (pandoc, mammoth, pdfplumber/pymupdf). Utilise ce skill quand l'utilisateur veut convertir un document en Markdown, importer un Word ou PDF, ou extraire le contenu d'un fichier pour le traiter. Se déclenche aussi pour "convertir en markdown", "importer ce word", "extraire ce PDF", "docx to md", "pdf to md".
---

# Document Converter — Word/PDF to Markdown

Skill de conversion de documents Word (.docx) et PDF (.pdf) en Markdown (.md) en utilisant des outils **locaux** (pas d'API externe).

## Outils supportés

| Outil | Format | Images | Tables | Qualité |
|-------|--------|--------|--------|---------|
| **pandoc** (recommandé) | .docx | .docx seulement | Excellent (gfm) | Excellent |
| **mammoth** (fallback) | .docx | Oui | Médiocre | Correct |
| **pymupdf** | .pdf | Oui | Non | Bon |
| **pdfplumber** | .pdf | Non | Oui (basique) | Correct |

> **Important** : pandoc est quasi-obligatoire pour obtenir des tableaux exploitables. Les fallbacks (mammoth, pdfplumber) produisent des résultats dégradés pour les documents contenant des tableaux.

## Scripts de conversion

Les scripts Python sont dans `scripts/` relatif à ce skill :

| Script | Fichier | Rôle |
|--------|---------|------|
| Word to Markdown | `scripts/convert_docx.py` | Conversion brute docx → md |
| PDF to Markdown | `scripts/convert_pdf.py` | Conversion brute pdf → md |
| Nettoyage automatique | `scripts/cleanup_md.py` | Post-traitement HTML→pipe tables, artefacts, images |
| Bootstrap pandoc | `scripts/ensure_pandoc.py` | Détecte ou télécharge pandoc portable |

### Usage

```bash
# Word
python "<skill_dir>/scripts/convert_docx.py" "<input.docx>" "<output.md>"

# PDF
python "<skill_dir>/scripts/convert_pdf.py" "<input.pdf>" "<output.md>"

# Nettoyage automatique (après conversion)
python "<skill_dir>/scripts/cleanup_md.py" "<output.md>"
```

Les scripts gèrent automatiquement le fallback entre outils :
- **convert_docx.py** : pandoc d'abord (auto-téléchargé via `ensure_pandoc.py` si absent), mammoth via npx si le téléchargement échoue
- **convert_pdf.py** : pymupdf d'abord, pdfplumber en fallback

## Installation de pandoc

### Option 1 — Installation système (recommandé)

```bash
# Windows
choco install pandoc          # Chocolatey
scoop install pandoc          # Scoop
winget install pandoc         # Winget

# macOS
brew install pandoc

# Linux
sudo apt install pandoc
```

### Option 2 — Téléchargement portable (sans install)

Si l'utilisateur ne peut pas installer pandoc, télécharger le binaire portable :

```bash
# Windows — télécharger le zip portable
$version = "3.6.4"
$url = "https://github.com/jgm/pandoc/releases/download/$version/pandoc-$version-windows-x86_64.zip"
$tempDir = Join-Path $env:TEMP "pandoc-portable"
$zipPath = Join-Path $env:TEMP "pandoc.zip"

Invoke-WebRequest -Uri $url -OutFile $zipPath
Expand-Archive -Path $zipPath -DestinationPath $tempDir -Force
Remove-Item $zipPath

# Le binaire est dans $tempDir/pandoc-$version/pandoc.exe
# Ajouter au PATH temporairement :
$env:PATH = "$tempDir/pandoc-$version;" + $env:PATH
```

```bash
# Linux/macOS
VERSION="3.6.4"
TEMP_DIR=$(mktemp -d)
curl -L "https://github.com/jgm/pandoc/releases/download/$VERSION/pandoc-$VERSION-linux-amd64.tar.gz" \
  | tar xz -C "$TEMP_DIR"
export PATH="$TEMP_DIR/pandoc-$VERSION/bin:$PATH"
```

> Vérifier la dernière version sur https://github.com/jgm/pandoc/releases

### Dépendances Python (pour PDF)

```bash
pip install pymupdf       # PDF avec images
pip install pdfplumber    # PDF texte + tables (fallback)
```

## Format de sortie pandoc

Le format pandoc utilise **obligatoirement** :

```
gfm
```

- `gfm` (GitHub Flavored Markdown) : produit les tableaux les plus exploitables avec une bonne préservation de la structure

> **Ne pas utiliser** le format `markdown` par défaut (ajoute des lignes vides entre les rangées des tableaux, résultats difficilement exploitables).

## Workflow de conversion

### Étape 1 — Détecter le format

Identifier l'extension du fichier source :
- `.docx` → Word → `convert_docx.py`
- `.pdf` → PDF → `convert_pdf.py`
- Autre → non supporté (informer l'utilisateur)

### Étape 2 — Convertir

Exécuter le script Python correspondant. Le script :
1. Détecte les outils disponibles (pandoc, mammoth, pymupdf, pdfplumber)
2. Utilise le meilleur outil disponible
3. Extrait les images dans un dossier `assets/` à côté du fichier .md
4. Applique un post-traitement de base (suppression des artefacts)

### Étape 2b — Nettoyage automatique

Exécuter `cleanup_md.py` sur le fichier converti. Le script :
1. Convertit les `<img>` HTML en markdown `![](path)`
2. Corrige les chemins d'images (backslashes → forward slashes)
3. Supprime les ancres et spans vides, les tags `<u>`, les commentaires vides
4. Supprime les lignes TOC (`#_Toc` anchors, lignes de points)
5. Convertit les `<table>` HTML simples en pipe tables markdown
6. Supprime les lignes vides excessives

### Étape 3 — Post-traitement (agent sonnet)

Lancer l'agent `agents/post-processor.md` pour le nettoyage contextuel du Markdown :

1. **Page de garde** — supprimer ou convertir en titre `# Titre du document` + metadata (auteur, version, date)
2. **Table des matières (TOC)** — supprimer la TOC générée par Word (lignes de points, liens `#` cassés). Ne PAS reconstruire de TOC — les headings markdown suffisent
3. **En-têtes/pieds de page répétés** — supprimer les répétitions (numéros de page, titre du document, "Confidentiel")
4. **Tableaux HTML** — convertir les `<table>` HTML en pipe tables markdown quand c'est possible (tableaux simples sans fusion de cellules)
5. **Tableaux cassés** — reformater les tableaux qui n'ont pas survécu à la conversion
6. **Hiérarchie des titres** — vérifier que `#`/`##`/`###` est cohérente
7. **Images-schemas** — les images qui représentent des schémas (architecture, flux, workflows, diagrammes) doivent être converties en diagrammes textuels :
   - Utiliser **Mermaid** (flowchart, sequence, erDiagram, etc.) via les skills `mermaid-diagram` ou `mermaid-erd`
   - Utiliser **Excalidraw** via le skill `excalidraw-diagram` pour les schémas visuels complexes
   - Supprimer l'image d'origine une fois le diagramme textuel créé
   - Les images non-schema (photos, captures d'écran, logos) restent en l'état
8. **Images classiques** — vérifier que les liens vers `assets/` sont corrects et que les fichiers existent
9. **Encodage** — vérifier UTF-8, corriger les caractères corrompus
10. **Lignes vides excessives** — supprimer les séquences de plus de 2 lignes vides

### Étape 4 — Validation

Signaler à l'utilisateur :
- Nombre de pages converties (si applicable)
- Nombre d'images extraites et leur emplacement
- Sections qui ont mal converti (formatage perdu, tableaux cassés)
- Si le PDF était scanné (pas de texte extrait → suggérer OCR)
- Outil utilisé (pandoc / mammoth / pymupdf / pdfplumber)

## Extraction d'images

| Source | Outil | Images extraites ? | Emplacement |
|--------|-------|--------------------|-------------|
| .docx | pandoc | Oui | `assets/` (via `--extract-media`) |
| .docx | mammoth | Oui | Même dossier que le .md |
| .pdf | pymupdf | Oui | `assets/` |
| .pdf | pdfplumber | Non | — |
| .pdf | pandoc | Non | — |

## Limites

| Limite | Detail |
|--------|--------|
| PDF scannés | Aucun outil ne fait d'OCR — les PDF images produisent un .md vide |
| Mise en forme complexe | Colonnes, zones de texte, SmartArt peuvent être perdus |
| Formules | Les formules Word ne sont pas converties en LaTeX par mammoth |
| PDF protégés | Certains PDF avec mot de passe ne peuvent pas être ouverts |
| Tableaux sans pandoc | mammoth et pdfplumber produisent des tableaux de qualité médiocre |

## Output

| Element | Detail |
|---------|--------|
| **Format** | Markdown (.md) |
| **Images** | Extraites dans `assets/` à côté du fichier .md |
| **Emplacement** | Même dossier que le fichier source, ou spécifié par l'utilisateur |

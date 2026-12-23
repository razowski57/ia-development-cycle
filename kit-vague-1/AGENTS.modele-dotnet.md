# AGENTS.md — <nom du dépôt>

<!--
Modèle de fichier d'instructions pour un dépôt .NET (legacy .NET Framework / WinForms et/ou API .NET).
À copier à la racine du dépôt sous le nom AGENTS.md (lu par Copilot, Codex et d'autres).
Pour Claude Code, créer un CLAUDE.md qui contient la ligne : @AGENTS.md
Copilot lit aussi .github/copilot-instructions.md : un lien vers AGENTS.md suffit.
Remplacer tout ce qui est entre <…>, supprimer ce commentaire. Viser moins de 150 lignes :
ce fichier est relu à chaque session, il doit être court et factuel.
-->

## Le dépôt en bref

- **Rôle** : <ex. back office Non-Life, gestion des contrats>
- **Type** : <application WinForms .NET Framework 4.x n-tier | API .NET <version> du domaine <contrat / sinistre / document>>
- **Solution** : `<chemin/vers/Solution.sln>`
- **Projets principaux** :
  - `<Projet.UI>` : formulaires WinForms, **affichage seulement** (la logique métier n'y est pas ajoutée).
  - `<Projet.Metier>` : règles de gestion.
  - `<Projet.Donnees>` : accès aux données.
  - `<Projet.Tests>` : tests (<MSTest | NUnit | xUnit>).

## Commandes

| But | Commande |
|---|---|
| Build | `<ex. msbuild Solution.sln /p:Configuration=Debug>` ou `<dotnet build>` |
| Tous les tests | `<ex. vstest.console.exe … | dotnet test>` |
| Tests d'un projet | `<…>` |
| Format / analyse | `<ex. dotnet format --verify-no-changes>` |

N'invente pas d'autre commande. Si une commande échoue pour une raison d'environnement, arrête-toi et dis-le.

## Où sont les décisions

- ADR : `<docs/adr/>`
- Specs : `<docs/specs/ ou lien wiki>`
- Conventions de code : `<.editorconfig, docs/conventions.md>`
- Carte des domaines et des API cibles : `<lien>`

## Conventions

- **Commits** : Conventional Commits, en <français | anglais>, `type(scope): description`, footer `Refs: <TICKET>`.
- **Branches** : `type/<TICKET>-description-courte`, depuis `<main | develop>`.
- **Une PR = un sujet.**
- **Tests** : nommage `<Methode_Contexte_ResultatAttendu>` ; tests de caractérisation marqués `[TestCategory("Caracterisation")]`.
- **Logs** : <Serilog / log4net / …> ; aucune donnée personnelle dans les logs.
- **Observabilité (API)** : <OpenTelemetry, conventions de nommage des traces et métriques>.
- **Messages Kafka (API)** : <emplacement des schémas, règle de compatibilité>.

## Zones sensibles

Ne pas modifier sans accord explicite de l'humain :

- `<ex. calcul de prime, tarification>`
- `<ex. scripts de migration de base>`
- `<ex. configuration des pipelines Azure DevOps / Jenkins>`
- `<ex. fichiers *.config contenant des chaînes de connexion>`

## Données

- Les tests utilisent des données **fictives** uniquement (`<emplacement des jeux de test>`).
- Aucune donnée réelle d'assuré, de contrat ou de sinistre ne doit apparaître dans le code, les tests, les commits ou les échanges avec l'IA.

## Agents et skills

Ce dépôt utilise le kit vague 1 (doctrine version `<x.y.z>`) :
agents `ticket-triage`, `feature-implement`, `implementer`, `self-review` ;
skills `doctrine-commune`, `tdd-legacy-dotnet`.

Les gestes irréversibles (commit, push, PR, merge, déploiement) restent humains.

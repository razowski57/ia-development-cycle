# Organisation de la Solution

## Structure racine

```
Solution/
├── Directory.Build.props          # Configuration globale de build
├── Directory.Build.targets        # Targets de build partagés
├── Directory.Packages.props       # Central Package Management
├── {Solution}.slnx                # Fichier solution (format slnx)
├── .editorconfig                  # Conventions de formatage
├── src/
│   ├── Commons/                   # Librairies partagées
│   ├── Host/                      # AppHost (Aspire orchestration)
│   ├── Frontend/                  # React monorepo
│   └── {Domain}/                  # Vertical slices
├── tests/                         # Tests (miroir de src/)
└── tools/                         # Outils internes
```

## Directory.Build.props — Configuration globale

Appliqué automatiquement à tous les projets de la solution :

```xml
<Project>
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>
  </PropertyGroup>

  <!-- Documentation XML pour les projets non-test -->
  <PropertyGroup Condition="!$(MSBuildProjectName.EndsWith('.Tests'))">
    <GenerateDocumentationFile>true</GenerateDocumentationFile>
  </PropertyGroup>

  <!-- Analyseurs de code -->
  <ItemGroup>
    <PackageReference Include="SonarAnalyzer.CSharp" />
    <PackageReference Include="Microsoft.CodeAnalysis.NetAnalyzers" />
  </ItemGroup>
</Project>
```

## Directory.Packages.props — Central Package Management

Toutes les versions NuGet sont centralisées. Aucun projet ne définit de version individuellement.

```xml
<Project>
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <!-- Framework -->
    <PackageVersion Include="Microsoft.EntityFrameworkCore" Version="10.0.x" />
    <PackageVersion Include="Microsoft.AspNetCore.OpenApi" Version="10.0.x" />
    <!-- Tests -->
    <PackageVersion Include="xunit" Version="2.9.x" />
    <PackageVersion Include="NSubstitute" Version="5.x" />
    <!-- Observabilité -->
    <PackageVersion Include="OpenTelemetry" Version="1.x" />
  </ItemGroup>
</Project>
```

## Conventions de nommage des projets

| Type | Convention | Exemple |
|------|-----------|---------|
| Librairie partagée | `Commons.{Concern}` | `Commons.Core`, `Commons.EntityFramework` |
| API d'un domaine | `{Domain}.Api` | `KycCampaigns.Api` |
| Applications | `{Domain}.Applications` | `KycCampaigns.Applications` |
| Domaine | `{Domain}.Domains` | `KycCampaigns.Domains` |
| Infrastructure | `{Domain}.Infrastructure` | `KycCampaigns.Infrastructure` |
| Migrator | `{Domain}.Migrator` | `KycCampaigns.Migrator` |
| Tests | `{Project}.Tests` | `Commons.Core.Tests` |

## Conventions de namespaces

- File-scoped namespaces obligatoires : `namespace KycCampaigns.Domains.Entities;`
- Le namespace suit la structure des dossiers sauf exception justifiée
- `#pragma warning disable IDE0130` autorisé quand le namespace diverge du chemin

## Commons.* — Librairies partagées

Chaque librairie Commons a une responsabilité unique :

| Librairie | Responsabilité |
|-----------|---------------|
| `Commons.Core` | Mediator (abstractions + implémentation), Result pattern, Validation, Identity |
| `Commons.Domains` | Entity base classes, StronglyTypedId, AggregateRoot |
| `Commons.AspNetCore` | Extensions HTTP, Security middleware, Authorization handlers |
| `Commons.EntityFramework` | DbContext helpers, Filtering, Sorting, Query extensions |
| `Commons.Json` | JSON serialization, StronglyTypedId converters |
| `Commons.Specifications` | Specification pattern pour requêtes complexes |
| `Commons.Specifications.Npgsql` | Implémentation PostgreSQL des specifications |
| `Commons.Testing` | Fixtures, builders, utilitaires de test partagés |
| `Commons.ServiceDefaults` | Aspire, OpenTelemetry, Health checks, Service discovery |
| `Commons.Security.Infrastructure` | Security migrator, Keycloak integration |

## Règles d'ajout d'un nouveau projet Commons

1. Vérifier qu'aucun Commons existant ne couvre le besoin
2. Le nommer `Commons.{Concern}` (concern = préoccupation technique, pas domaine métier)
3. Il ne doit JAMAIS référencer un projet de domaine métier
4. Documenter sa responsabilité dans cette table
5. Ajouter la spécification technique dans `specifications/` si c'est une nouvelle brique

## Host / AppHost

Le projet Host utilise Microsoft Aspire pour orchestrer :
- Les APIs de chaque domaine
- Les bases de données (containers)
- Les services d'identité (Keycloak)
- Les migrations

## .editorconfig

Règles critiques :
```ini
indent_style = space
indent_size = 2
tab_width = 2
end_of_line = lf
charset = utf-8
```

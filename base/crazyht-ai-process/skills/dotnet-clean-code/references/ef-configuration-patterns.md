# Patterns — EF Core Configuration

## Configuration d'entité

```csharp
namespace {Domain}.Infrastructure.Data.Configurations;

/// <summary>
/// Configuration EF Core pour <see cref="{Entity}"/>.
/// </summary>
internal sealed class {Entity}Configuration: IEntityTypeConfiguration<{Entity}> {
  private const int NameMaxLength = 200;
  private const int DescriptionMaxLength = 2000;

  public void Configure(EntityTypeBuilder<{Entity}> builder) {
    ArgumentNullException.ThrowIfNull(builder);

    builder.ToTable("{Entities}");
    builder.HasKey(e => e.Id);

    // Propriétés
    builder.Property(e => e.Name)
      .IsRequired()
      .HasMaxLength(NameMaxLength);

    builder.Property(e => e.Description)
      .HasMaxLength(DescriptionMaxLength);

    // Relations
    builder.HasOne(e => e.{RelatedEntity})
      .WithMany()
      .HasForeignKey(e => e.{RelatedEntity}Id)
      .OnDelete(DeleteBehavior.Restrict);

    // Index
    builder.HasIndex(e => e.Name);
  }
}
```

## DbContext

```csharp
namespace {Domain}.Infrastructure.Data;

/// <summary>
/// Contexte EF Core pour le domaine {Domain}.
/// </summary>
internal sealed class {Domain}DbContext: DbContext {
  public {Domain}DbContext(
    DbContextOptions<{Domain}DbContext> options)
    : base(options) {
  }

  public DbSet<{Entity}> {Entities} => Set<{Entity}>();

  protected override void OnModelCreating(ModelBuilder modelBuilder) {
    ArgumentNullException.ThrowIfNull(modelBuilder);

    base.OnModelCreating(modelBuilder);

    modelBuilder.ApplyConfigurationsFromAssembly(
      typeof({Domain}DbContext).Assembly);
  }
}
```

## Règles

- `internal sealed class` pour les configurations et le DbContext
- 1 fichier de configuration par entité dans `Data/Configurations/`
- Constantes pour les magic numbers (`NameMaxLength`, etc.)
- `ArgumentNullException.ThrowIfNull(builder)` en début de `Configure()`
- `DeleteBehavior.Restrict` par défaut sur les foreign keys
- `AsSplitQuery()` si multiple includes
- Nom de table au pluriel
- Pas de lazy loading
- Pas d'espace avant `:` d'héritage
- Egyptian braces partout

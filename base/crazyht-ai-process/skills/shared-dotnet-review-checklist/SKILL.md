---
name: shared-dotnet-review-checklist
description: Plancher de correctness .NET d'une review back — EF Core (N+1, tracking, migrations), async/await, null-handling, IDisposable, concurrence. Utilise ce skill pour écrire du code .NET correct par construction et pour reviewer la dimension correctness back. Se déclenche pour "EF Core", "N+1", "async", "CancellationToken", "null", "NRE", "dispose", "migration", "DbContext", "concurrence".
---

# .NET Review Checklist

Skill **commun** : le **plancher de correctness back** partagé entre ceux qui écrivent le code .NET
(correct par construction) et ceux qui le reviewent (`review-back`). Mêmes points des deux côtés —
une seule source de vérité.

> Référencé par `review-back` (postures *juger*/*corriger*/*chercher*) **et** par les writers
> (`us-implement`, `bug-fix`, posture *construire*). Le **comment** (matrice de couverture,
> sévérité) vient de `shared-review-protocol` ; ici, le **quoi**.
>
> Ce plancher couvre la **correctness** — il ne remplace pas `dotnet-clean-code` (conventions),
> `dotnet-architecture` (frontières) ni `shared-security-checklist` (exploitabilité).

## EF Core (le piège le plus fréquent)

- **N+1** : une requête dans une boucle, un `Include` manquant suivi d'accès lazy, une projection
  qui déclenche des allers-retours. Le rendu SQL/`ToList` se vérifie, pas se devine.
- **Tracking** : lecture seule → `AsNoTracking()` ; sinon le change tracker porte un coût et des
  surprises. Inversement, ne *jamais* `AsNoTracking` une entité qu'on va modifier.
- **Migration** : tout changement de modèle a sa migration **présente**, **réversible** (`Down`
  cohérent) et **sans perte** silencieuse (drop de colonne portant des données). Une migration
  absente alors que le modèle change est **bloquant**.
- **SQL brut** : pas de `FromSqlRaw`/`ExecuteSqlRaw` avec interpolation — paramètres. (Le volet
  injection est aussi dans `shared-security-checklist`.)
- **`SaveChanges` dans une boucle**, requêtes non filtrées (`ToList` sur table entière),
  `Include` en cascade qui explose le cartésien : signale l'impact.

## Async / await

- **Pas de sync-over-async** : `.Result`, `.Wait()`, `.GetAwaiter().GetResult()` sur du code async
  = risque de deadlock et de starvation du pool. **Majeur** au minimum.
- **`async void`** interdit hors handlers d'événements (exceptions non observables).
- **`CancellationToken`** propagé de bout en bout (endpoint → handler → EF/HTTP) — un token reçu et
  jamais passé est un finding.
- Pas d'`await` oublié (appel async dont la `Task` est ignorée → exécution/exception perdue).

## Null-handling

- **NRE** sur navigation properties EF non chargées, sur résultats de `FirstOrDefault`/`Find`, sur
  désérialisation. Le cas « rien trouvé » est-il géré ?
- Annotations nullables (`?`) respectées : pas de `!` (null-forgiving) qui masque un vrai risque.
- Validation des entrées **à la frontière** (contrôleur, handler) plutôt que NRE en profondeur.

## Ressources & cycle de vie

- `IDisposable` libéré (`using`) : `HttpClient` (préférer `IHttpClientFactory`), streams, connexions.
- **`DbContext`** : durée de vie scoped, **jamais partagé entre threads** (non thread-safe), pas
  capturé dans un singleton.

## Concurrence

- État mutable partagé sans synchronisation, `static` mutable, course sur un cache.
- Idempotence des handlers de messages (rejouabilité) — recoupe `review-integration`.

## Design (échelle de l'unité)

> **Frontière avec la review d'architecture** — le critère est l'échelle : *ce finding survit-il en
> ne regardant qu'un seul fichier ?* Si oui il est ici ; s'il faut voir deux modules pour le
> constater, il appartient à `shared-architecture-review-checklist`. Le **principe** est écrit une
> seule fois, là-bas ; ce qui suit en est l'expression idiomatique de cette stack.

- **Responsabilité** — un handler qui orchestre **et** décide **et** persiste ; une classe qui gagne
  un membre à chaque US sans jamais être découpée. La longueur n'est pas le critère, le nombre de
  raisons de changer l'est.
- **Connaissance dupliquée** — une forme d'identifiant recopiée en littéral (`"UserId-"`) alors
  qu'un `StronglyTypedId` la produit et la parse ; une valeur d'énumération réécrite dans une chaîne
  SQL, un nom de colonne physique en dur alors qu'une convention le dérive. Le critère de gravité :
  **que se passe-t-il quand les deux copies divergent ?** Si la réponse est « ça compile et ça casse
  à l'exécution », c'est majeur.
- **Généralisation prématurée** — une interface extraite du seul type qui l'implémente, `sealed`,
  uniquement pour permettre un mock ; un point d'extension sans second appelant ; un paramètre de
  configuration jamais changé. Deux occurrences ne justifient pas encore une abstraction.
- **Déméter et intimité** — les chaînes `a.B.C.D` qui font fuir la structure ; deux types qui se
  connaissent trop pour évoluer séparément.
- **Abstraction qui fuit** — `IQueryable` rendu par un repository, un `DbContext` ou un type EF dans
  une signature publique de couche applicative, une `DbUpdateException` qui traverse sans être
  traduite en `Result`. Modèle d'erreur mélangé : `Result` et `throw` sur le même chemin.
- **Substitution** — une implémentation qui lève `NotSupportedException`, ou qui rend `null` là où
  la documentation XML promet une valeur ; un port si large que les tests doivent simuler des
  membres qu'ils n'appellent jamais.

## Tests

La **couverture des comportements modifiés** relève du plancher transverse
`shared-test-coverage-checklist` — applique-le, ne le re-décris pas ici.

## Restitution

Termine par la **matrice de couverture** (`shared-review-protocol`) : une ligne par section
ci-dessus (EF Core, async, null, ressources, concurrence) avec verdict `OK`/`finding`/`N/A` + preuve
(`dotnet build`/`dotnet test`/analyzers passés, ou `fichier:ligne`).

## Red flags (t'arrêter)

- Un changement de modèle EF sans migration.
- `.Result`/`.Wait()` sur du code async.
- Un `DbContext` capturé hors d'un scope, ou partagé entre tâches parallèles.
- Un `FirstOrDefault` dont le `null` n'est jamais testé.

---
name: tdd-legacy-dotnet
description: Méthode test d'abord adaptée au code .NET existant, y compris le legacy .NET Framework / WinForms peu ou pas testé - tests de caractérisation, points de coupure (seams), extraction de la logique hors de l'IHM, tranches verticales. À charger pour toute écriture ou modification de code C#.
---

# TDD sur code .NET existant, y compris legacy

## 1. La loi

**Pas de code de production sans un test vu rouge d'abord**, et rouge **pour la bonne raison** : l'assertion métier échoue. Une erreur de compilation ou une donnée manquante n'est pas un rouge valable.

Cycle : **rouge → code minimal → vert → refactor** (tests toujours verts), puis on passe à la suite.

## 2. D'abord, savoir où l'on est

Avant d'écrire un test, établis et annonce :

| Question | Pourquoi |
|---|---|
| Le code touché a-t-il des tests ? Lesquels, avec quel framework (MSTest, NUnit, xUnit) ? | On suit le framework déjà en place, on n'en ajoute pas un second. |
| Le code est-il testable tel quel (dépendances injectées, pas de statique, pas d'accès direct à la base ou à l'IHM) ? | Sinon, il faut d'abord un point de coupure (partie 4). |
| Quelle est la commande de build et de test du dépôt ? | Elle est dans le fichier d'instructions du dépôt. Sinon, **demande** : ne devine pas. |

## 3. Code sans tests : caractériser avant de changer

Quand le comportement actuel n'est couvert par aucun test :

1. **Écris des tests de caractérisation** : ils décrivent ce que le code fait **aujourd'hui**, pas ce qu'il devrait faire. Tu observes la sortie réelle et tu l'inscris comme valeur attendue.
2. Ils doivent être **verts** sur le code actuel. Un test de caractérisation rouge signifie que tu n'as pas compris le comportement.
3. Nomme-les clairement (`Caracterisation_...` ou une catégorie `[TestCategory("Caracterisation")]`), pour qu'on sache qu'ils figent l'existant et ne valident pas une règle métier.
4. Si un comportement constaté semble faux, **ne le corrige pas en silence** : fige-le, signale-le, et demande s'il faut le corriger dans ce ticket ou dans un autre.
5. **Ensuite seulement**, écris le test rouge du changement demandé.

Pour des sorties volumineuses (calcul de prime, génération de document), un test d'approbation (*approval / snapshot*) est acceptable, avec des données **fictives**.

## 4. Créer un point de coupure sans tout casser

Pour rendre testable un code qui ne l'est pas, choisis le **plus petit** changement sûr, et annonce-le avant de le faire :

| Situation | Technique |
|---|---|
| Logique métier dans un gestionnaire d'événement WinForms (`button_Click`) | **Extraire** la logique dans une classe sans dépendance à `System.Windows.Forms`, que le formulaire appelle. Le formulaire garde l'affichage. |
| Dépendance statique ou `new` d'un service (base, fichier, horloge, `DateTime.Now`) | Introduire une **interface** et l'injecter par constructeur, avec un constructeur par défaut qui garde le comportement actuel si le conteneur n'existe pas. |
| Accès direct à la base dans la logique | Extraire un **référentiel** (interface) ; le test utilise une implémentation en mémoire. |
| Méthode privée trop grosse | Extraire une méthode `internal` et l'exposer aux tests via `InternalsVisibleTo`, plutôt que de rendre public. |

Règles :
- Ces extractions sont des **refactors** : comportement inchangé, prouvé par les tests de caractérisation.
- Elles restent **dans le périmètre** du ticket. Une refonte plus large devient une proposition, pas une action.
- Pas de nouvelle bibliothèque (mock, conteneur, framework de test) sans accord.

## 5. Vers les API par domaine

Quand une logique est extraite d'un écran WinForms et que le domaine a déjà une API cible (contrat, sinistre, document…) :
- **Ne la déplace pas** vers l'API dans le même ticket, sauf si c'est le sujet du ticket.
- Écris la classe extraite de façon à pouvoir la déplacer plus tard : pas de dépendance à l'IHM, entrées et sorties explicites.
- Signale l'opportunité dans « Relevé en passant ».

## 6. Tranches verticales

Une story se découpe en **tranches** livrables et testables de bout en bout, chacune avec :
- son test rouge attendu ;
- son périmètre de fichiers ;
- sa définition de « fini ».

On ne découpe pas en couches (« toute la base, puis tout le métier, puis l'écran ») : aucune couche seule n'est testable de bout en bout.

## 7. Ce qu'on rend à la fin d'une tranche

```text
Tranche : <n>/<total> — <objectif>
Tests de caractérisation ajoutés : <liste ou « aucun, code déjà couvert »>
Test rouge : <nom> · <commande> · <extrait de l'échec> · rouge pour la bonne raison : oui/non
Vert : <commande> · <résumé du résultat>
Refactor : <ce qui a été fait, ou « aucun »>
Fichiers touchés : <liste>
Écarts au plan / points à décider : <liste>
```

## 8. Signaux d'alarme

- Un test qui n'a jamais été vu rouge.
- Un test modifié pour devenir vert sans que la règle métier ait changé.
- `[Ignore]`, `Skip`, `Assert.Inconclusive` ajoutés pour faire passer la suite.
- Des données qui ressemblent à de vraies données d'assurés.
- Un fichier touché hors du périmètre annoncé.

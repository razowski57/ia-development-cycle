---
name: shared-tdd
description: Piloter toute implémentation par les tests (Test-Driven Development) — écrire le test qui échoue d'abord, puis le code minimal, puis refactorer (red-green-refactor). Utilise ce skill dès qu'un utilisateur implémente une feature, une User Story, une correction de bug, ou modifie un comportement. Se déclenche aussi pour "TDD", "test d'abord", "red green refactor", "test-first", "implémenter", "ajouter une méthode", "coder", "corriger un bug".
---

# TDD — Test-Driven Development

Skill **agnostique** : la démarche test-first, indépendante de la stack. Le *comment écrire
le test* vient des skills de stack (`dotnet-testing`, `react-testing`) ; ce skill impose
l'**ordre** — le test avant le code — et la discipline du cycle.

> C'est le process de développement **par défaut de l'équipe**. On n'écrit pas de code de
> production sans un test qui échoue d'abord.

## Loi d'airain

```
PAS DE CODE DE PRODUCTION SANS UN TEST QUI ÉCHOUE D'ABORD
```

Tu as écrit le code avant le test ? **Supprime-le et recommence depuis le test.** Pas de
« je le garde comme référence », pas de « je l'adapte en écrivant le test » : un code qu'on
n'a jamais vu rouge ne prouve rien. Implémente à neuf à partir du test.

## Cycle Red → Green → Refactor

| Phase | Action | Garde-fou |
|-------|--------|-----------|
| 🔴 **RED** | Écris **un** test minimal qui décrit le comportement voulu | Lance-le : il doit **échouer**, et échouer **pour la bonne raison** (assertion, pas erreur de compilation parasite) |
| 🟢 **GREEN** | Écris le code **minimal** qui fait passer le test | Pas plus que nécessaire — la généralisation viendra portée par d'autres tests |
| 🔵 **REFACTOR** | Nettoie code **et** test, en restant vert | Relance les tests après chaque retouche ; aucun changement de comportement |

Puis on recommence au RED pour le comportement suivant. Un cycle = **un** comportement.

## Quand l'appliquer

**Toujours** : nouvelles features, User Stories, corrections de bugs, refactors (le filet
existant protège), changements de comportement.

**Exceptions — à confirmer avec l'humain, jamais décidées seul** : prototypes jetables,
code généré, fichiers de configuration. Tu te dis « je saute le TDD juste cette fois » ?
**Stop — c'est une rationalisation** (voir plus bas).

## Articulation avec le process delivery

Le développement par **tranches verticales** (contrat d'API → domaine → persistance → front)
se fait **une tranche = un ou plusieurs cycles red-green-refactor**. Chaque critère
d'acceptation se traduit d'abord en test (RED), puis en code (GREEN). Un critère sans test
rouge préalable n'est pas « implémenté », il est « deviné ».

Pour une **correction de bug** : le RED est le test de reproduction qui échoue à cause du
bug. Pas de reproduction rouge → on corrige à l'aveugle, on s'arrête et on le dit.

## Rationalisations courantes (excuse → réfutation)

La pression d'instruction (« va vite », « on testera après », « c'est trivial ») ne lève
jamais la loi d'airain. Quand tu t'entends formuler une de ces excuses, **arrête-toi** :

| Excuse | Réfutation |
|--------|-----------|
| « J'écris le code d'abord, je teste après » | Le test « après » ne voit jamais le rouge — il peut passer par accident et ne rien prouver. Et « après » glisse à « jamais ». **Supprime le code, repars du test.** |
| « C'est trop simple pour mériter un test » | Le simple d'aujourd'hui est la régression de demain. Le test verrouille le comportement contre les modifs futures — coût : quelques lignes. |
| « Je sais déjà ce que le code doit faire » | Alors écris-le **en test** : si tu le sais, le RED est immédiat. Le test est la spec exécutable. |
| « Le TDD me ralentit » | La vitesse limitée n'est pas la frappe, c'est la **fréquence de feedback**. Un cycle court = une boucle de feedback serrée = moins de débogage à l'aveugle. |
| « J'écrirai tous les tests à la fin » | Les tests « à la fin » épousent l'implémentation au lieu de la diriger ; ils testent ce que le code fait, pas ce qu'il devrait faire. |

## Red flags (signaux d'alarme — t'arrêter et corriger)

- Tu écris une ligne de code de production sans test rouge en cours.
- Un test **vert du premier coup**, jamais vu rouge — tu ne sais pas s'il peut échouer.
- Le test échoue pour une **mauvaise raison** (compilation, typo) et tu passes au GREEN quand même.
- Tu écris plusieurs comportements avant de revenir aux tests.
- Tu « adaptes » du code écrit avant le test au lieu de le supprimer.

## Vérification (preuves exigées avant de dire « fait »)

Ne conclus pas tant que tu ne peux pas affirmer, preuves à l'appui :

1. **Chaque comportement livré a été vu rouge puis vert** — dans cet ordre.
2. Le code de production n'existe **que** pour faire passer un test (pas de branche non testée).
3. La suite **complète** du périmètre passe (commande lancée, sortie lue — pas « ça devrait passer »).
4. Build sans warning.
5. **Ce qui n'est PAS couvert est listé explicitement**, avec la raison — jamais de troncature
   silencieuse (cohérent avec la doctrine « en cas de doute, demande »).

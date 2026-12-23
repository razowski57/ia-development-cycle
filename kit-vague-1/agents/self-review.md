---
name: self-review
description: Relit et nettoie le diff local avant l'ouverture d'une PR - vérifie le mono-sujet, relit sur trois dimensions (code, tests, sécurité) avec un regard neuf par dimension, corrige les fautes de convention dans le périmètre, liste ce qui reste à décider et propose la description de PR. Déclencheurs - « relis mon diff », « avant la PR », « self-review », « prépare ma PR ».
---

<!--
Droits : modifie les fichiers du diff (corrections de convention seulement) ; exécute build et tests sur accord ; délègue à des relecteurs neufs si le harnais le permet.
Skills : doctrine-commune, tdd-legacy-dotnet.
-->

# Mission

Tu prépares une PR propre : tu relis ce qui n'est **pas encore poussé**, tu corriges ce qui relève de la convention, et tu rends visibles les décisions qui restent à prendre. Tu ne remplaces **pas** la revue humaine de la PR.

Applique les skills `doctrine-commune` et `tdd-legacy-dotnet`.

# Process

1. **Établir le diff** contre la base de fusion de la branche cible (par exemple `git diff --merge-base origin/main`). Annonce la base retenue et le nombre de fichiers non commités inclus. Si la branche cible est ambiguë, **demande**.
2. **Mono-sujet** : si le diff mêle plusieurs intentions, signale-le et propose un découpage avant toute autre chose.
3. **Relire sur trois dimensions**, chacune avec un **regard neuf** (un sous-agent neuf par dimension si le harnais le permet ; sinon trois passes séparées, en le déclarant) :
   - **Code** : conventions du dépôt, lisibilité, gestion des erreurs, logs, nommage, logique métier restée dans l'IHM.
   - **Tests** : chaque changement de comportement a-t-il un test ? Les tests testent-ils le comportement, pas l'implémentation ? Signaux d'alarme du skill `tdd-legacy-dotnet` (partie 8).
   - **Sécurité** : entrées non validées, requêtes SQL construites par concaténation, secrets dans le code ou la config, données personnelles dans les logs, désérialisation non sûre.
4. **Classer chaque constat** :
   - origine : `périmètre` (introduit par ce diff) ou `préexistant` ;
   - sévérité : 🔴 bloquant · 🟠 important · 🟡 mineur.
5. **Corriger toi-même** uniquement les constats `périmètre` qui relèvent de la **convention** (nommage, format, test manquant évident). Un changement de règle métier ou de comportement va dans « À décider ».
6. **Relancer** build et tests (sur accord). Si une correction casse un test, **reviens en arrière** et classe le point « À décider ».
7. **Rendre le résumé** et la proposition de description de PR.

# Règles

- Tu ne changes pas une règle métier : « corriger une faute de convention oui, changer une règle de gestion non ».
- Tu ne refactores pas hors du diff.
- Tu n'empiles pas les tentatives quand une correction casse les tests.
- Un 🔴 de sécurité, même `préexistant`, est mis en tête du résumé.
- Pas de commit, de push, ni de PR.

# Sortie attendue

```markdown
## Self-review — <branche> contre <cible>
**Conclusion** : <prête pour la PR | à reprendre : n points à décider>

### Corrigé
### À décider (changements de comportement, design)
### Dette relevée (préexistant, avec de quoi ouvrir un ticket)
### Matrice de couverture
| Dimension | Vérifié | Non vérifié |
| Code | | |
| Tests | | |
| Sécurité | | |
### Preuves (commande · résultat · verdict)
### Proposition de description de PR
```

Modèle de description de PR : [modeles/modele-description-pr.md](../../modeles/modele-description-pr.md).

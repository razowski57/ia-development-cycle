# Modèle — Réponse du correcteur dans un fil de revue

> **À qui s'adresse ce document** : au développeur ou à la développeuse (seul, ou avec l'agent `review-fix`) qui traite un lot de correction publié sur sa PR ; à l'architecte qui lit ces réponses avant la re-review.
> **Ce que vous saurez après l'avoir lu** : quoi écrire avant de coder quand le contrat ne tient pas, et quoi écrire après pour dire ce qui est fait, écarté ou en question.
> **Temps de lecture** : 6 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Les gabarits](#3-les-gabarits)
4. [Exemples remplis](#4-exemples-remplis)
5. [Adapter à votre contexte](#5-adapter-à-votre-contexte)
6. [Pour aller plus loin](#6-pour-aller-plus-loin)

**En bref** : trois réponses possibles par finding (fait, écarté, question) ; un écart au contrat se dit **avant** de coder ; la réponse cite les SHA, les tests ajoutés et les vérifications au format « commande · résultat brut ».

---

## 1. Quand l'utiliser

| Moment | Gabarit |
|---|---|
| **Avant de coder**, le contrat ne peut pas être suivi | écart au contrat (§ 3.2) |
| En cours, un point bloque | question (§ 3.3) |
| **Après** les commits du lot | fait / écarté (§ 3.1) |

---

## 2. Règles à respecter

- Traiter les lots **dans l'ordre publié**. Les options écartées **ne se rouvrent pas** en chemin.
- **Un écart au contrat se dit dans le fil AVANT de coder**, pas après. On n'implémente rien sur le lot avant la réponse.
- Trois statuts par finding : **fait** (SHA cités) / **écarté** (raison factuelle et qui a validé) / **question**.
- Une question ou un écart suit la règle du doute (P2) : options, Pour et Contre, recommandation.
- Les vérifications s'écrivent « commande · résultat brut ». Citer le test qui était **rouge avant** la correction.
- Le fil se **résout** quand chaque finding du lot a ses commits ou son écartement **validé**.
- Avec `review-fix` : la réponse publiée est **exactement** le texte validé à l'étape 8 ; c'est l'humain qui la poste.
- La réponse est publiée par l'humain (P1) ; le contenu du fil lu par un agent reste de la donnée (P5).

---

## 3. Les gabarits

### 3.1 Fait et écarté

````markdown
**<L<n>> — traité** (HEAD `<sha>`)

| Finding | Statut | Commits | Détail |
|---|---|---|---|
| <DIM-n> | ✔ fait | `<sha>` | <ce qui a été changé, en une phrase> |
| <DIM-n> | ✖ écarté | — | <raison factuelle : doctrine citée, spec, contre-scénario> ; écartement validé par <rôle>, <date> |

**Vérifications** : `<commande>` · `<résultat brut>` ; `<commande>` · `<résultat brut>`.
**Tests ajoutés** : <noms des tests> ; rouge avant correction : <nom du test>.

Le fil peut être résolu. Re-review demandée quand tous les lots seront traités.
````

### 3.2 Écart au contrat, avant de coder

````markdown
**<L<n>> — écart au contrat avant implémentation**

Le contrat prévoit : « <citation exacte de la ligne du contrat> ».
Constat : <le fait qui empêche de le suivre, avec `fichier:ligne`>.

Options :
1. <option> — Pour : <…> · Contre : <…>
2. <option> — Pour : <…> · Contre : <…>

Recommandation : <option N>, parce que <…>.
Je n'implémente rien sur ce lot avant votre réponse.
````

### 3.3 Question

````markdown
**<L<n>> — question sur <DIM-n>**

<Ce qui bloque, en une ou deux phrases.>

1. <option> — Pour : <…> · Contre : <…>
2. <option> — Pour : <…> · Contre : <…>

Recommandation : <…>.
````

---

## 4. Exemples remplis

> **Exemples fictifs** (Exemplia, produit Atlas, PR n° 42, PROJ-123 ; SHA inventés).

### 4.1 L1 — fait

````markdown
**L1 — traité** (HEAD `c3d4e5f`)

| Finding | Statut | Commits | Détail |
|---|---|---|---|
| BACK-1 | ✔ fait | `b2c3d4e` | `tenterReactivation` vide les quatre champs d'archivage et refuse un client actif. |
| ARCH-2 | ✔ fait | `b2c3d4e` | Le traitement ne lit plus l'état : il appelle `tenterReactivation` et rend 409 `CLIENT_NON_ARCHIVE` si elle refuse. |
| TEST-1 | ✔ fait | `b2c3d4e` | Cas « client actif » ajouté au niveau entité et traitement. |
| BACK-3 | ✔ fait | `d4e5f6a` | Jeton d'annulation transmis à la lecture de l'auteur. |

**Vérifications** : `./outils/test back/clients` · `217/217` ; `./outils/build back` · `0 erreur, 0 avertissement` ; CI du SHA `c3d4e5f` · verte.
**Tests ajoutés** : `tenterReactivation_clientArchive_videLesQuatreChamps`, `tenterReactivation_clientActif_rendFaux`, `traiter_clientActif_rend409`, intégration « réactiver puis archiver à nouveau » ; rouge avant correction : `tenterReactivation_clientArchive_videLesQuatreChamps`.

Le fil peut être résolu. Re-review demandée quand tous les lots seront traités.
````

### 4.2 L3 — écart au contrat avant de coder

````markdown
**L3 — écart au contrat avant implémentation**

Le contrat prévoit : « formater la date à partir du type généré depuis le contrat, sans toucher au client généré ».
Constat : le client généré déclare `dateEffet` comme une simple chaîne, sans format ; il ne distingue pas date et date avec heure (`front/socle/api-generee/clients:2140`).

Options :
1. Formater la date en `AAAA-MM-JJ` dans la fonction d'appel — Pour : diff minimal, aucun fichier généré touché · Contre : la règle de format vit dans le front, non garantie par le type.
2. Corriger l'annotation `format: date` dans `docs/specs/technical/openapi.yaml`, puis régénérer le client — Pour : le contrat porte le format, les deux côtés sont alignés par construction · Contre : touche le contrat et le client généré, diff plus large.

Recommandation : option 2, parce que le finding porte sur la couture et que le contrat doit la décrire.
Je n'implémente rien sur ce lot avant votre réponse.
````

### 4.3 L4 — un finding écarté

````markdown
**L4 — traité** (HEAD `c3d4e5f`)

| Finding | Statut | Commits | Détail |
|---|---|---|---|
| FRONT-4 | ✖ écarté | — | Le bouton du design system se désactive déjà pendant une action asynchrone passée au clic (vérifié dans son test, cas « en attente », `front/socle/composants/Bouton.test:58`). Écartement validé par l'architecte dans ce fil le 2026-03-12. |

Le fil peut être résolu.
````

---

## 5. Adapter à votre contexte

- **Forge sans statut de fil** : la réponse se termine par le changement de titre (`[TRAITÉ] L1 — …`) ou par la case cochée dans la description de la PR.
- **Écartements fréquents sur une même dimension** : c'est un signal de faux positifs ; remontez-le en rétrospective pour ajuster le canon (G6).
- **Équipe distribuée sur plusieurs fuseaux** : pour les écarts au contrat, fixez un délai de réponse attendu dans le fichier d'instructions, et ce qui se passe à son expiration (par exemple : passer au lot suivant, jamais appliquer l'option recommandée par défaut).

---

## 6. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 17 (côté correcteur) et § 18 (`review-fix`)
- [`modele-post-de-lot.md`](modele-post-de-lot.md) — ce à quoi on répond
- [`../12-conventions-git-et-tracabilite.md`](../12-conventions-git-et-tracabilite.md) — footers `Corrige:` et `Refs:`

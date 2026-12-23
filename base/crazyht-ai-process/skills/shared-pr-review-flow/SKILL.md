---
name: shared-pr-review-flow
description: Conversation de review sur une PR/MR — publication des findings en un post résumé informatif plus un post par lot de fix (un thread traitable séparément), composition des lots (l'agent propose, l'architecte tranche), réponse du correcteur lot par lot avec commits Corrige: <DIM-n>, tracking finding ↔ fix et re-review. Utilise ce skill pour publier une review sur une PR/MR ou pour y répondre. Se déclenche pour "publier la review", "poster les findings", "lot de fix", "répondre à la review", "traiter les commentaires de la PR", "Corrige:", "re-review", "thread de review".
---

# PR Review Flow

Skill **commun** (méthode de process) : la **conversation de review sur la PR/MR** — la
publication côté reviewer (`architect-review`), la réponse côté correcteur (le dev, `bug-fix`,
`us-implement`). Le *quoi* d'un finding (format, sévérité, origine, contrat) vit dans
`shared-review-protocol` ; la structure du rapport vit dans `references/report-format.md` de
`shared-architecture-review-checklist` ; ici, **comment tout cela circule sur la forge**.

## Le modèle : un post résumé, puis un post par lot

**Post résumé — informatif, aucune action attendue.** Le rapport consolidé, publié en commentaire
général de la PR : bandeau de verdict, synthèse, index, findings détaillés en trois sections
(auto-portants), zones grises, glossaire des agents, matrice de couverture. Il s'ouvre par le
marqueur : *« Ce post est informatif — aucune action n'est attendue ici ; les actions demandées
sont dans les posts de lots qui suivent. »* Il porte l'arbitrage (options, retenu) mais **pas les
contrats de mise en œuvre** — le contrat voyage là où sera le correcteur au moment d'agir : dans le
lot.

**Un post par lot — un thread, une unité de travail.** Chaque lot est publié comme un fil séparé,
pour être discuté, traité et résolu indépendamment des autres. Un post de lot porte :

- le titre du lot et les findings couverts, chacun avec sa **description** : un résumé en quelques
  lignes destiné à un humain — le fait et sa conséquence concrète, sans jargon ni détail
  technique — pour que le correcteur comprenne le lot sans quitter le thread. L'identifiant
  (`SEC-1`, `BACK-3`) renvoie au post résumé pour le détail complet (extrait, scénario, options),
  qui n'est **pas dupliqué** ;
- la solution retenue et le **contrat de mise en œuvre consolidé** du lot
  (`shared-review-protocol` § « Le contrat de mise en œuvre »), options écartées en une ligne
  chacune — elles posent des barrières ;
- ses dépendances (« après le lot 1 ») quand l'ordre compte ;
- l'attente de traçabilité : chaque commit du lot porte `Corrige: <DIM-n>`
  (`shared-git-conventions`), un footer par finding fermé.

Un finding **sans ancrage** `fichier:ligne` (le structurant d'architecture : « le même besoin est
résolu de trois façons ») entre dans un lot comme les autres — un lot ne dépend pas du diff. La
**dette relevée** (Out-scope) ne fait pas de lot : elle reste dans le post résumé avec ses drafts
de tickets, soumis à go — les lots ne portent que ce qui se corrige dans cette PR.

## Composer les lots : l'agent propose, l'architecte tranche

Un lot = un ensemble de findings dont la correction se décide et se livre **ensemble** — même
cause, même décision de design, même zone. L'agent propose le découpage au moment du tri
(regroupement par cause, comme la synthèse), avec pour chaque lot son intitulé, ses findings et son
ordre ; l'architecte valide, recompose ou écarte. **Rien n'est publié sans son go explicite**, et
le go couvre le découpage autant que le contenu — un découpage subi engage le correcteur à la
place du reviewer.

**Un finding d'origine `périmètre`, hors aggravation, dont l'issue proposée n'est pas la
correction va dans un lot « à la décision de l'auteur ».** Quand sa ligne coût / gain propose
d'accepter l'état et de le tracer, de le sortir des lots de correction à sévérité inchangée, ou
de le sortir vers un ticket transverse (`shared-review-protocol` § « État parfait, état
acceptable »), l'agent ne le range pas dans un lot de correction : il le place dans un lot à part,
intitulé *à la décision de l'auteur*, que l'architecte valide au tri comme les autres. Ce lot porte, pour chaque finding, sa description, **l'issue proposée et le
contrat de mise en œuvre** — sans lui, un `majeur` sorti des lots de correction perdrait son
contrat, puisque le
post résumé n'en porte pas. L'auteur tranche **dans ce fil** : il corrige (commits `Corrige:`), ou
il applique l'issue proposée en écrivant sa raison. Le fil se résout dans les deux cas. La décision
reste ainsi au destinataire, qui n'est pas là au moment du tri, et le finding garde sa sévérité
dans le post résumé.

Trois cas n'y vont jamais :

- **Une aggravation** : elle se corrige avant merge et entre dans un lot de correction ordinaire
  (`shared-review-protocol` § « Routage, décision de merge, aggravation »).
- **Un `préexistant`** : son issue n'est pas la correction non plus, mais il n'est pas dû à la PR.
  Il reste dans l'Out-scope du post résumé avec son draft de ticket, comme toute la dette relevée
  (§ « Le modèle : un post résumé, puis un post par lot ») — l'auteur n'a pas à trancher dans un
  fil une dette qu'il n'a pas créée.
- **Un finding dont le destinataire est l'architecte** — le sujet touche une partie commune. Il
  est présent au tri et y tranche : le finding entre dans un lot de correction, ou reste dans le
  post résumé avec l'issue retenue et sa raison. Il ne va pas dans le lot de l'auteur.

## Publier : un seul go, tout part ensemble

Après le tri : le post résumé d'abord, puis les posts de lots dans leur ordre de traitement.
L'auteur reçoit une review complète, pas un feuilleton. **Seuls les lots restent actifs au sens de
la forge** : le résumé n'attend aucune action, il ne doit jamais compter comme discussion ouverte —
sur une forge dont la policy exige la résolution des threads avant merge, un résumé publié `active`
bloquerait la PR au nom d'un post qui dit lui-même n'attendre aucune action. La démarche est la
même sur les trois forges, seul l'outil change :

- **GitLab** — le résumé en **note simple** (`create_note`, non résolvable — jamais en thread),
  puis **un thread résolvable par lot** (`create_merge_request_thread`) : le fil se résout quand le
  lot est traité.
- **GitHub** — CLI `gh` : `gh pr comment` par post. Les commentaires généraux n'ont pas de statut —
  rien à fermer pour le résumé ; le correcteur répond au commentaire du lot, la clôture se lit au
  tracking.
- **Azure DevOps** — API REST (PAT en Basic, identifiant vide) : un **thread** par post
  (`POST {org}/{projet}/_apis/git/repositories/{repo}/pullRequests/{id}/threads?api-version=7.1`,
  sans `threadContext`). Le thread du **résumé est créé `status: closed`** (il naîtrait `active`
  par défaut) ; **seuls les threads de lots naissent `active`** et se résolvent au traitement.
- **Aucune forge joignable** — rends le résumé et les lots formatés prêts à coller, et dis
  explicitement que rien n'a été publié.

## Répondre : lot par lot, commits tracés

Le correcteur traite les lots **dans l'ordre publié** :

1. lit le lot, son contrat et ses barrières — les options écartées ne se rouvrent pas en chemin ;
2. implémente, et committe avec `Corrige: <DIM-n>` — un footer par finding fermé ; un écart au
   contrat se dit **dans le thread du lot avant** de coder, pas après ;
3. répond dans le thread du lot : fait (commits cités) / écarté avec sa raison / question ;
4. le thread se résout quand chaque finding du lot a ses commits ou son écartement motivé.

Le lot « à la décision de l'auteur » se traite de la même façon, à ceci près que l'issue proposée
y est une réponse recevable : pour chaque finding, l'auteur écrit qu'il corrige (commits cités) ou
qu'il retient l'issue, avec sa raison et l'endroit où elle est tracée.

Quand tous les lots sont traités ou explicitement écartés, demander la **re-review** : elle
**relit le diff en entier** — une correction peut casser ailleurs que là où elle répond — et le
tracking `DIM-n` ↔ `Corrige:` lui montre ce qui est fermé et ce qui reste ouvert.

## Red flags

- Un post de lot sans contrat de mise en œuvre — le contrat resté dans le post résumé renvoie le
  correcteur au mauvais endroit.
- Le détail d'un finding dupliqué du post résumé vers un lot (la divergence est garantie) — la
  **description courte est attendue**, c'est le détail (extrait, scénario, options) qui ne voyage
  pas. Un lot qui ne cite pas ses `DIM-n`, ou dont un finding n'a pas de description.
- Des lots publiés sans le go de l'architecte sur le découpage, ou un post résumé qui demande des
  actions.
- Un finding dont l'issue proposée était « accepter », « sortir des lots de correction » ou
  « ticket transverse »,
  glissé dans un lot de correction, ou disparu du post résumé — au lieu du lot « à la décision de
  l'auteur ».
- Un `majeur` du lot « à la décision de l'auteur » publié sans contrat de mise en œuvre.
- Une aggravation, un `préexistant` ou un sujet que l'architecte tranche au tri, rangé dans le
  lot « à la décision de l'auteur ».
- Un post résumé publié comme discussion ouverte (thread `active`, fil résolvable) : seuls les lots
  portent un statut à résoudre.
- Un commit de correction sans `Corrige: <DIM-n>`, ou un thread de lot résolu sans commit ni
  raison d'écartement.
- Une re-review bornée aux lignes des lots au lieu du diff entier.

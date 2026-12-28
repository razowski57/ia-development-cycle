---
name: shared-a11y-checklist
description: Canon d'accessibilité front de la stack (React 19, shadcn/ui, Tailwind 4) pour la conformité RGAA / WCAG 2.1 AA. Utilise ce skill pour écrire des interfaces accessibles par construction et pour reviewer la dimension a11y. Se déclenche pour "a11y", "accessibilité", "RGAA", "WCAG", "clavier", "focus", "aria", "contraste", "lecteur d'écran".
---

# A11y Checklist

Skill **commun** : le canon accessibilité **partagé** entre ceux qui écrivent l'UI (accessibilité
par construction) et ceux qui la reviewent. Une seule source de vérité — sinon le writer livre une
chose et le reviewer en vérifie une autre. Cible : **RGAA / WCAG 2.1 niveau AA**.

> Référencé par `review-front` (posture *juger*/*chercher*) **et** par les writers
> (`us-implement`, `bug-fix`, posture *construire*). Mêmes règles des deux côtés.

## HTML sémantique & rôles

- Balises natives d'abord (`button`, `a`, `nav`, `main`, `ul`, `header`…) — chacune apporte rôle,
  état et clavier gratuitement. Un `div onClick` n'est ni focusable, ni annoncé, ni activable au clavier.
- Un seul `main`, hiérarchie de titres (`h1`→`h2`…) cohérente, landmarks pour structurer la page.
- `role` n'est légitime que si aucune balise native ne convient — pas pour « habiller » un `div`.

## Noms accessibles & labels

- Chaque contrôle interactif a un **nom accessible** : texte visible, `aria-label`, ou `aria-labelledby`.
- **Icône-bouton sans texte** (poubelle, croix, menu) = `aria-label` obligatoire, sinon « bouton » muet.
- Le nom accessible doit **inclure le texte visible** (sinon échec WCAG 2.5.3 « label in name »).

## Navigation clavier & focus

- **Tout** ce qui est cliquable est atteignable et activable au clavier (Tab, Entrée, Espace, Échap).
- **Focus trap** des `Dialog`/`Sheet`/`Popover` shadcn : un overlay custom doit piéger le focus,
  le restaurer au déclencheur à la fermeture, et fermer sur Échap.
- Ordre de tabulation logique (suit le flux visuel) ; pas de `tabindex` positif.
- **Focus visible** toujours présent : ne jamais supprimer l'outline sans `:focus-visible` équivalent.

## ARIA (usage correct ET abus à éviter)

- *« No ARIA is better than bad ARIA »* : un mauvais rôle dégrade l'accessibilité au lieu de l'aider.
- Pas d'ARIA redondant avec la sémantique native (`role="button"` sur un `<button>`).
- Les états dynamiques sont reflétés : `aria-expanded`, `aria-selected`, `aria-current`, `aria-pressed`.

## Contraste de couleurs

- Texte **4.5:1** (3:1 pour grand texte), composants/icônes informatifs **3:1**.
- Ne jamais coder une info par la **couleur seule** (erreur en rouge + texte/icône).
- Vérifier les variantes Tailwind faibles (`text-muted-foreground`, `*-400`) sur leur fond réel.

## Formulaires

- Chaque champ a un `label` **associé** (`htmlFor`/`id`), pas un simple placeholder.
- Erreurs **annoncées** : message lié via `aria-describedby`, champ marqué `aria-invalid`.
- Champs requis explicites ; messages d'erreur dans une live region ou reliés au champ.

## Images & médias

- `alt` descriptif pour les images porteuses de sens ; `alt=""` (vide) pour les décoratives.
- Pas d'information uniquement visuelle sans alternative textuelle.

## Live regions, skip links & mouvement

- Notifications/toasts/erreurs asynchrones dans une **`aria-live`** (`polite` ou `assertive`).
- **Skip link** « Aller au contenu » en tête de page pour bypasser la navigation au clavier.
- Respecter **`prefers-reduced-motion`** : pas d'animation imposée à qui la refuse.

## Tests (interroger comme un utilisateur)

- React Testing Library : cibler par **`getByRole`** / **`getByLabelText`** — pas par `getByTestId`.
- Un test qui passe par `data-testid` ne prouve **rien** sur l'accessibilité réelle.

## Rationalisations courantes (excuse → réfutation)

| Excuse | Réfutation |
|--------|-----------|
| « shadcn gère déjà l'a11y » | shadcn fournit des primitives accessibles, pas ton intégration : un `Dialog` recomposé, une icône-bouton sans `aria-label`, un contraste cassé restent **ta** responsabilité. |
| « C'est du Tailwind, pas besoin de penser a11y » | Tailwind ne pose que des styles. La sémantique, les rôles, le focus et le contraste ne sortent pas d'une classe utilitaire. |
| « Personne n'utilise le clavier ici » | Lecteurs d'écran, navigation au clavier, contrôles assistifs : tu ne connais pas tes utilisateurs, et le RGAA est une obligation, pas une hypothèse. |
| « On ajoutera l'a11y après » | « Après » n'arrive jamais et le rattrapage coûte dix fois plus. L'accessibilité se construit dès le markup. |

## Red flags (signaux d'alarme — t'arrêter)

- Un `div`/`span` cliquable (`onClick`) sans rôle ni gestion clavier.
- Une icône-bouton sans nom accessible (`aria-label`).
- Un overlay/Dialog custom sans focus trap ni restauration du focus ni fermeture Échap.
- Un `outline: none` (ou `focus:outline-none`) sans alternative `:focus-visible`.
- Une info portée par la couleur seule, ou un contraste sous 4.5:1.
- Un champ de formulaire sans `label` associé, une erreur non reliée au champ.
- Un test qui cible par `testid` au lieu du rôle/label.

## Vérification (preuves exigées avant de dire « accessible »)

1. **axe / Lighthouse a été lancé** sur les écrans concernés — sortie lue, violations traitées.
2. Le parcours a été **fait à 100% au clavier** (Tab/Entrée/Espace/Échap), focus visible et piégé.
3. Les **contrastes** ont été **mesurés** (texte 4.5:1, composants 3:1) sur le fond réel.
4. Ce qui n'a **pas** pu être vérifié est listé explicitement avec la méthode de confirmation —
   jamais de troncature silencieuse (doctrine « en cas de doute, demande »).

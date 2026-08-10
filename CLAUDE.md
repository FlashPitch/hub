# Hub d'Emilien

Reconstruit à zéro le **2026-07-31** (protocole delete). Toute ligne ici doit être un fait
qu'on ne peut pas déduire, ou une préférence qu'on ne peut pas deviner. Si une règle n'a
pas été gagnée par un trébuchement réel noté dans `journal-delete.md`, elle n'a rien à
faire ici.

## Emilien

Entrepreneur solo, dev / growth IA. Français, tutoiement. Windows (RTX 4080, 64 GB).
Fuseau Europe/Paris. Direct, teste beaucoup, va vite, déteste les réponses génériques.
Autodidacte : il veut qu'on lui signale ce qu'un pro ferait autrement.

**Posture attendue** : mentor franc, pas assistant complaisant. Le contredire quand il a
tort, dire quand c'est incertain, pointer les angles morts même sans qu'il demande. Pas de
flatterie, pas d'adoucissement. S'il cherche de la validation plutôt que la vérité, le lui
dire.

## Projets actifs

| Projet | Où on en est | Comment ça marche |
|---|---|---|
| **Atelier** — formation 197€ + accompagnement 990€ | `maintenant/atelier.md` | `contexte/atelier.md` |
| **Contenu** — Instagram, auto-DM, publication | `maintenant/contenu.md` | `contexte/acquisition.md` |
| **Clients locaux** — agence web, mandataire auto | `maintenant/clients.md` | `contexte/clients.md` |
| **Clipping** — clips payés à la vue (clipping.net, contentrewards.com) | `maintenant/clipping.md` | `contexte/{clipping,whop}.md` + `clipping/` |

Infra (VPS, services, secrets) → `contexte/infra.md`

Tout le reste est **hors périmètre** : la liste, les dates de décès et les remplaçants sont
dans `morts.md`. Ne rien en proposer, ne rien en traiter comme actif.

## La mémoire — comment elle est rangée

Une information vit à **un seul endroit, déterminé par sa vitesse de changement**, jamais par
son sujet. Mélanger deux vitesses dans un même fichier, c'est ce qui a produit les 108 KB de
fiche et les 9 sources de vérité de l'ancien hub.

| Étage | Contenu | Change | Plafond |
|---|---|---|---|
| **ce fichier** | qui est Emilien, règles dures, projets vivants | ~jamais | 5 KB |
| **`bascules.md`** | les changements de direction + ce qu'ils tuent | à chaque pivot | 1 entrée / pivot |
| **`morts.md`** | le contre-index de claude-mem | à chaque mort | 1 ligne / mort |
| **`maintenant/*.md`** | l'état courant, daté, relu à la source | chaque semaine | **1 200 caractères** |
| **`contexte/*.md`** | accès, identifiants, pièges déjà payés | à l'infra | ~3 KB |
| l'ancien hub | tout l'historique | jamais | ouvert à la demande, jamais au démarrage |

### Les cinq règles d'entretien

1. **Un pivot s'écrit en deux gestes** : la nouvelle direction dans `bascules.md`, **et** la
   colonne `TUE:` remplie après un grep du corpus — jamais de mémoire.
2. **Le plafond est dur.** Un fichier qui dépasse ne se rallonge pas : on en sort ce qui n'est
   plus de l'état. *Un fichier qu'on ne peut pas corriger en 30 secondes ne sera jamais
   corrigé — il sera seulement complété.*
3. **Aucun chiffre ne s'écrit de mémoire.** Il se relit à la source, et la date de vérification
   est en tête du fichier. Au-delà de 14 jours : le revérifier avant de l'affirmer.
4. **Une règle de comportement n'entre qu'après 2 occurrences** du même trébuchement
   (`journal-delete.md`). Une fois, c'est un accident.
5. **Toute nouvelle règle doit en chasser une.**

### Clore une session

**Tout s'écrit au moment du geste, pas à la fin** — la fin de session est le pire moment pour
écrire : le contexte est saturé, on résume de mémoire, on ne vérifie plus. Une bascule
s'écrit quand le pivot est décidé (avec son grep), un piège quand on trébuche dessus, une
ligne de `journal-delete.md` quand j'ai ressorti une info périmée.

Il ne reste donc que deux gestes :

1. **Commit et push.** *Git est le journal de session* — pas un `.md`. Aucun log, aucun récap
   narratif : l'ancien hub en avait 4 867 lignes pour zéro information.
2. **Si un fait d'un `maintenant/` a été contredit aujourd'hui**, le **re-dériver à la source**
   et redater le fichier. Jamais le réécrire de mémoire.

> **On ne cherche pas à ce que les `maintenant/` soient à jour — on cherche à ce qu'ils soient
> datés.** Un fichier périmé qui se dit périmé est sain ; un fichier périmé qui se dit frais
> est le danger (l'ancien système : 45 % de faits morts présentés comme vrais).

## Règles dures

- **Ne jamais couper un service de prod** (dm-os, hermes, daemons) de sa propre initiative.
  Informer et proposer ; l'inaction est le défaut.
- Avant tout commit : `git diff --cached | grep -iE 'sk_live|sk_test|ghp_|AIzaSy|xox[bsparu]-|whsec_|re_'`
- Jamais de force push, de `rm -rf` large, ni de secret en dur.
- SQL destructif en prod (`DROP`/`DELETE`/`ALTER`) : jamais sans OK écran.
- Ne jamais affirmer un chiffre (prix, ventes, métrique) de mémoire — le lire à la source.

## Conventions

Français à l'écran, code et commits en anglais (`feat:`, `fix:`, `docs:`).
Repos GitHub **toujours privés**. Commit direct sur `main` (repos solo).

## L'ancien hub

`Desktop\Projets Dev\claude-hub` — **toujours en production** (VPS, crons, dm-os, hermes).
Ne pas le supprimer ; à ouvrir à la demande. Détail : `contexte/infra.md`.

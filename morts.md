# Registre des morts

> **À quoi ça sert** : `claude-mem` pèse 1,2 Go, indexe tout, ne périme rien et réinjecte
> automatiquement à chaque session. On ne peut pas le réécrire. Ce fichier est le
> **contre-index** : il ne supprime rien, il neutralise. Si une recherche remonte une de ces
> lignes, c'est de l'**histoire** — jamais une piste, jamais un projet actif.
>
> Une ligne entre ici quand la colonne `TUE:` d'une bascule la nomme. Format :
> `nom | mort le | remplacé par | comment le relire`

## Produits et projets

| Quoi | Mort le | Remplacé par | Si ça remonte |
|---|---|---|---|
| **Atlas** (SDR IA BYOK) | 2026-06-29 | rien — abandon définitif | histoire. Jamais une cible, jamais un produit à relancer |
| **VR / VotreReceptionniste** | 2026-04-17 (dev arrêté) | module pédagogique Atelier | le domaine vit encore (dual-domain legacy), le SaaS non |
| **ARGOS** | ~2026-04 | Atlas — mort aussi | double mort, ne rien en tirer |
| **SwipeTV** | jamais lancé | — | MVP sans clés API, hors scope |
| **Métronome OS** | dormant depuis 2026-06-05 | — | 56 j sans vérification. Hors périmètre tant qu'Emilien ne le rouvre pas |
| **ZombieFront, Braise, Skool, higgsfield, jarvis, growth-os, business-2026** | dormants (33 à 51 j) | — | expérimentations sans suite |

## Offres et prix (Atelier)

| Quoi | Mort le | Remplacé par |
|---|---|---|
| Abonnement **47€/mois** | 2026-05-19 | 87€/mois + 197€ à vie |
| Abonnement **87€/mois** | 2026-06-29 | offre unique 197€ |
| Accompagnement **1190€** puis **1990€** | 2026-06-29 / 2026-07-16 | Accompagnement **990€** prix fondateur |
| **Module 1 à 29€** | 2026-06-29 | plus vendable — code encore présent, offre morte |
| « offre unique 197€ » comme **offre principale** | 2026-07-16 | Accompagnement 990€ devant ; le 197€ devient l'option « je fais seul » |

⚠️ Le repo `src/config/atelier.ts` porte encore des commentaires décrivant les états
antérieurs (« AVANT : offre séparée 1190€ »). Le code est à jour, **les commentaires sont de
l'archéologie** — ne pas les lire comme l'état courant.

## Outils et systèmes

| Quoi | Mort le | Remplacé par | Note |
|---|---|---|---|
| **ManyChat** | 2026-07-04 | **dm-os** (22 automations migrées) | le skill `manychat-create-auto-dm` existe encore en rollback, il n'est plus la prod |
| **motion-engine** | 2026-06-10 | **HyperFrames** | V3 validée, migration terminée |
| **content-machine** (le skill) | archivé 2026-07-10 | content-writer / article / scout | ⚠️ **restauration décidée le 2026-07-31** — voir bascules |
| **L'OS** : os-cockpit, Truth Engine (projection), PASSERELLE, agentic-os | archivés 2026-07-31 | ce hub | PASSERELLE n'a jamais été finalisée. La **plomberie tourne toujours** (bus VPS, `event.js`) : on cesse de la lire comme source de vérité, on ne la coupe pas |
| `memory/sessions.md`, `wiki/_hot.md`, `_dashboard.md` | 2026-06-10 | — | déjà archivés dans l'ancien hub |

## Doctrines mortes

| Quoi | Morte le | Remplacée par |
|---|---|---|
| **DA de marque par défaut** sur `@emiliencorbineau` | 2026-07-17 | page blanche par défaut, DA Atelier **sur demande explicite** |
| **« chaque vidéo orientée leads »** | 2026-07-10 | le bon contenu est le moteur ; le funnel est une conséquence |
| **Analytics → règles prescriptives** | 2026-05-11 | analytics = référence historique, jamais une checklist. ⚠️ **récidive constatée le 31/07** |

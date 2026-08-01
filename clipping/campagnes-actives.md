# Scan des campagnes actives — clipping.net

> Relevé le **2026-07-31**. Tri : marge de budget restante → taux → seuil → coût de prod.
> **Scan partiel : 18 fiches lues sur 34** (l'extension Chrome a lâché en cours de route).
> Les budgets bougent vite — au-delà de 7 j, revérifier avant de produire.

## Ce qu'il faut regarder (et pas ce que la carte affiche)

Une campagne `Active` ne veut rien dire. Ce qui compte : **au moins une bounty `Active`
avec une barre de budget < 100 %**. Sur les 18 fiches lues, **11 n'ont rien d'exploitable**
malgré leur badge `Active`. Deux `Disabled` très différents :
`100% filled` = budget consommé · `0% filled` = vague pas encore ouverte (ex. Dunkman
League gère des vagues `week-1` / `week-2`).

## Le classement

| # | Campagne | Bounty | Taux | Budget | Jours | Seuil | Paiement |
|---|---|---|---|---|---|---|---|
| **1** | **CSGORoll** | `csgo-roll` | $150/100K | **14 %** | 256 | 100K | PayPal |
| **2** | **SportsDream** | `raptor` | $200/100K | **26 %** | 207 | 100K | PayPal |
| **3** | **John Malek** | `text-overlay-1` | $250/100K | 66 % → **67 %** (01/08) | 220 | 100K | PayPal |
| 4 | John Malek | `other-1` | $250/100K | 88 % → **89 %** (01/08) | 220 | 100K | PayPal |
| 5 | **Dave Asprey** | `3` | $125/100K | *non lu* | 114 | **50K** | PayPal |
| 6 | Zeds Dead | `zeds-dead` | $100/100K | 72 % | **15** | 100K | PayPal |

> 🔴 **Le budget se consomme, pas le compteur de jours.** Les deux bounties John Malek ont pris
> **+1 point en 24 h**. À ce rythme `text-overlay-1` sature en ~33 j et `other-1` en ~11 j,
> alors que la carte annonce 220 jours. *(2 points de mesure — fragile, mais ça inverse la
> lecture : trier sur la barre de budget, jamais sur les jours restants.)*

**CSGORoll est très en avance** : 14 % de budget consommé, 15 clips seulement pour 718 K
vues — presque personne dessus, 256 jours devant. C'est le meilleur ratio marge/concurrence
du lot.

### Écartées malgré une bounty active

| Campagne | Pourquoi |
|---|---|
| Beyond Petro | $300/100K et 75 % libre, mais **7 jours** — fini avant qu'un compte soit vérifié |
| JasonTheWeen | pot $7,5 K mais **finit dans 10 h**, et 6,6 K clips / 198 M vues déjà : part ≈ 0 |
| Lacy | pot $25 K mais **min 1 M vues**, et paiement en USDC (ETH) — pas PayPal |
| Michael Carbonara | 9 bounties, 3 premières `Disabled`, paiement USDC — non conclusif, à rouvrir |

### Mortes ou fermées (rien à faire aujourd'hui)

Dunkman League · Lanah Cherry · Christina & Amber · Streamer U · Cochise · Future ·
Flavcity · Hulu · Montana Tucker · UFC (2 j)

## Les canaux d'annonces du sponsor

Trois types de bandeaux datés sur les fiches, tous à relire avant de produire :

| Type | Campagne | Contenu |
|---|---|---|
| `Warning` | John Malek (12 juil.) | consignes strictes sur les text-overlay memes ; empiler du giveaway = ban |
| `Warning` | Beyond Petro (28 juil.) | source imposée `thecoolestshow.com/episodes` ; recopier plastic-detox = sanction |
| `Warning` | Lacy (15 juil.) | adresse USDC obligatoire sinon exclusion |
| `Violations` | Lanah Cherry (26 juil.) | un clip qui n'identifie pas la créatrice = kick, non payé, ou les deux |
| `Violations` | JasonTheWeen (2 juil.) | logo poussé hors cadre ou minuscule = non payé |
| `Update` | Zeds Dead (22 juil.) | mentionner Toronto, **pas** Red Rocks |

→ Ces messages disent surtout une chose : **les sponsors relisent les clips à la main** et
sanctionnent le travail bâclé. C'est la contrainte la plus dure pour toute automatisation.

## Restant à scanner (16)

`man-on` · `plaqueboymax` · `iceman` · `skylar-mae` · `dunkman` · `club-cumming` ·
`marlon` · `tjr` · `higgsfield` · `clix-lacy-tapcap` · `alex-monahan` · `netflix-comedy` ·
`james-sexton` · `canadas-drag-race` · `rupauls-drag-race-uk-vs-the-world` ·
`michael-carbonara` (bounties 4 à 9)

Deux d'entre elles ont le **seuil le plus bas de toute la plateforme (25 K)** :
`james-sexton` et `canadas-drag-race`. À prioriser au prochain passage.

Toutes les URL suivent `/dashboard/campaigns/<slug>-x-clipping`.
Les 5 campagnes `Private` (Kick Hispano, Kick Clipping, Stake Bounties, Opium 0.1,
Clipping AE) exigent une candidature via `discord.gg/clipping` — non explorées.

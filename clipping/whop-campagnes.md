# Scan des campagnes — contentrewards.com

> Relevé le **2026-08-11**. **143 campagnes parsées** depuis `/discover`.
> ⚠️ **Scan partiel** : le listing se charge progressivement, des sources tierces annoncent
> 400-500 campagnes. Ce sont celles rendues au premier chargement.
> Les budgets bougent vite — au-delà de 7 j, revérifier avant de produire.

**Budget encore ouvert sur les 143 : $753 727. 54 campagnes à plus de 80 % libres.**
*Pour comparaison, clipping.net au 31/07 : 71 campagnes, meilleur taux $250/100K.*

## Comment refaire ce scan en 2 minutes

`get_page_text` sur `contentrewards.com/discover` (sortie ~50 KB, persistée sur disque), puis
le parseur `scratchpad/parse_cr.py` : il découpe sur `Join Campaign`, lit `$consommé/$total`,
participants et `$X/1K`, et sort trois classements. **Ne pas payer de scraper Apify pour ça.**

Ce que le script **ne** donne pas et qui décide vraiment : le `Min`/`Max` par post et le ratio
`vues ÷ soumissions`. Ces deux-là ne sont que sur la fiche → passage un par un (`OpenCLI`).

## Le classement — trié sur la marge, jamais sur le taux

| Campagne | $/100K | reste | %libre | part. | $/part. |
|---|---|---|---|---|---|
| **Sprout** (AI job search) | **$500** | $23 413 | **100 %** | 143 | **164** |
| **LiveMap** (navigation sociale) | $100 | **$44 388** | 99 % | 223 | **199** |
| **Renji Bijoy** — *« High MAX payout! »* | $300 | **$48 748** | 97 % | 547 | 89 |
| **Winna** (crypto casino) | **$500** | $13 230 | 55 % | 155 | 85 |
| **Jimmy Lai** (liberté de la presse) | **$500** | $9 582 | 96 % | 160 | 60 |
| **FundedNext** (prop trading) | $100 | $7 437 | 99 % | **98** | 76 |
| Boxabl (maisons pliables) | $50 | **$77 772** | 91 % | 3 000 | 26 |
| Topps (cartes à collectionner) | $100 | $38 349 | 96 % | 685 | 56 |
| Arena Club (Derek Jeter) | $100 | $19 976 | **100 %** | 314 | 64 |
| Yomi Denzel | $150 | $24 169 | 81 % | 369 | 65 |
| Klap (AI repurposing) | $150 | $6 990 | **100 %** | 199 | 35 |
| Robin (réveil IA) | $200 | $13 156 | 97 % | 488 | 27 |

**Taux extrêmes — des mirages, pas des cibles** : `Long-form UGC` **$1 500/100K** (autre métier,
c'est de l'UGC long) · `Token Narratives` $1 000/100K mais **$526** restants · `FundingPips`
$900/100K mais **$970** restants. Un taux énorme sur un budget vide ne vaut rien.

## 🟢 Les campagnes à marché non-US — la porte de sortie du problème d'audience

| Campagne | Marché visé | $/100K | reste | %libre |
|---|---|---|---|---|
| **David Scheuer** | **marché espagnol** | **$500** | $5 363 | 89 % |
| **Sunny Dancer** | **UK + Irlande** | $160 | $7 796 | 84 % |
| MC Braz | **Brésil** | $125 | $790 | 79 % |
| Zeina | **pop arabe** | $200 | $1 841 | 18 % |

Aucune campagne explicitement **francophone** dans les 143 lues — mais la catégorie existe, donc
elle peut apparaître. **À chercher en priorité au prochain scan.**

## Mesure de référence — CapCut, pour calibrer

`CapCut Clipping | $30k Budget | $2 CPM` (Propaganda), au 11/08 :

| Vues totales | Soumissions | Vues/clip | Budget distribué | Top earner |
|---|---|---|---|---|
| 348 500 | 15 000 | **≈ 23** | **$698 / $30 000** (2,3 % en ~1 mois) | `Hustlix` 75 912 vues ≈ **$151** |

Top 3 = 157 305 vues = **45 % de toute la campagne**. Contrôle : 348 500 × $2/1K = $697 ≈ $698. ✅

→ **C'est le garde-fou.** Avant de produire, ouvrir `Analytics` et refaire ce calcul. Une
campagne dont `vues ÷ soumissions` est sous le seuil de payout ne paie pas la médiane.

## Restant à faire

- Ouvrir les fiches du top 12 pour relever **`Min` par post** (le vrai gate) et le ratio
  `vues ÷ soumissions` — le tri actuel est incomplet sans ça.
- Compléter le scan au-delà des 143 (pagination / lazy-load).
- Chercher une campagne à marché francophone.

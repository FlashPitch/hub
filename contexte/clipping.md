# clipping.net — mécanique et pièges

> Terrain reconnu le **2026-07-31** (compte `Sonarezz` / izan.officiel@gmail.com).
> Chiffres relus à la source ce jour-là. Au-delà de 14 j : revérifier avant d'affirmer.

## Comment on est payé

| Modèle | Ce que ça veut dire |
|---|---|
| **Payrate** | taux fixe par vue. `$250/100K` = $2,50 / 1 000 vues |
| **Pot-style** | part du pot au prorata de tes vues. 20 % des vues = 20 % du budget |

**Deux seuils cumulatifs, pas un** — c'est le point le plus mal compris :
- **par post** : un clip doit passer **1 000 vues** pour que ses vues comptent ;
- **au total** : le « Min X views to qualify » de la carte est le **cumul sur toute la
  campagne**, pas par clip. Il va de 25 K à 700 K selon la campagne.

Paiement jamais instantané : fin de campagne → review qualité → validation sponsor.
Méthode imposée par campagne (PayPal, crypto) — aucune alternative. Vues rafraîchies
**toutes les 12 h**. YouTube compte les *engaged views*, pas les impressions.

## Les trois pièges déjà payés

1. **La carte de listing ment.** *Montana Tucker* s'affiche `Active · 822 days left ·
   $250/100k` alors que sa bounty est `Disabled` et son budget **100 % filled** : elle ne
   paie plus rien. La vérité est dans la fiche, bloc **Bounties** : statut de chaque bounty
   + barre `% filled` (vert = sain, jaune ≈ 88 %, plein = mort). **Ne jamais trier sur le
   listing.**
2. **Le Doc meurt avec la campagne.** Celui de Montana Tucker renvoie 404. Un Doc
   inaccessible = campagne à écarter, pas un bug.
3. **Google Docs rend son texte en canvas** → `get_page_text` revient vide. Passer par
   `https://docs.google.com/document/d/<ID>/mobilebasic`, qui sert du HTML pur.

## Repères d'URL

```
/dashboard/campaigns              listing (71 campagnes au 2026-07-31)
/dashboard/campaigns?q=<terme>    recherche filtrée, état dans l'URL
/dashboard/campaigns/<slug>       fiche — slug type: john-malek-x-clipping
/dashboard/accounts               comptes sociaux liés
```

Sur la fiche : un bandeau **Warning** daté peut porter une consigne du sponsor
(ex. John Malek, 12 juil.) — c'est un canal d'annonces vivant, à relire avant de produire.

## Prérequis bloquants avant toute soumission

`Upload` renvoie « Setup required » tant que les deux ne sont pas faits :
1. **méthode de paiement** (PayPal) renseignée ;
2. **au moins un compte social lié ET vérifié** (YouTube / Instagram / TikTok).

Au 2026-07-31 : **aucun compte lié**, aucun paiement configuré. Rien ne peut être soumis.

## Règles de la plateforme qui contraignent l'automatisation

- « low-quality, **blatantly automated**, or low-effort posts » → retrait de la campagne.
- **Pas de doublon sur un même compte** (la règle vise le compte, pas le réseau).
- **Audience matching** : une campagne « English audience » exige 50 %+ d'audience de pays
  anglophones. C'est ici que se joue le routage par pays.
- Posts publics jusqu'au paiement — les clients revérifient après la fin de campagne.

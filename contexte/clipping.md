# clipping.net — mécanique et pièges

> Compte `Sonarezz`. Terrain reconnu le **31/07**, soumission et doc plateforme relues
> le **01/08**. Au-delà de 14 j : revérifier.

## Comment on est payé

**Payrate** = taux fixe par vue (`$250/100K` = $2,50 / 1 000 vues).
**Pot-style** = part du pot au prorata (20 % des vues = 20 % du budget).

**Deux seuils cumulatifs, pas un** — le point le plus mal compris :
- **par post** : un clip doit passer **1 000 vues** pour que ses vues comptent ;
- **au total** : le « Min X views to qualify » est le **cumul sur toute la campagne**,
  pas par clip. De 25 K à 700 K selon la campagne.

Paiement en fin de campagne : review qualité → validation sponsor. Vues rafraîchies
**toutes les 12 h**. YouTube compte les *engaged views*, pas les impressions.

## Les trois pièges déjà payés

1. **La carte de listing ment.** *Montana Tucker* : `Active · 822 days left · $250/100k`
   alors que sa bounty est `Disabled`, budget **100 % filled**. La vérité est dans le bloc
   **Bounties** de la fiche : statut + barre `% filled`. **Ne jamais trier sur le listing** —
   et trier sur le budget, pas sur les jours restants.
2. **Le Doc meurt avec la campagne** (Montana Tucker → 404). Doc inaccessible = campagne
   à écarter, pas un bug.
3. **Google Docs rend son texte en canvas** → `get_page_text` revient vide. Passer par
   `docs.google.com/document/d/<ID>/mobilebasic`, qui sert du HTML pur.

## Repères d'URL

```
/dashboard/campaigns          listing (71 campagnes au 31/07)
/dashboard/campaigns/<slug>   fiche — slug type: john-malek-x-clipping
/dashboard/clips              clips soumis + statut
/dashboard/accounts           comptes sociaux liés
/docs/clippers/rules          règles plateforme (accordéons — cliquer pour lire)
```

Le bandeau **Warning** de la fiche porte les consignes du sponsor — à relire avant de produire.

## Soumettre — le geste que tout le monde oublie

**Prérequis** : `Upload` reste « Setup required » sans PayPal **et** un compte social
lié+vérifié. Faits depuis le 01/08 (`@kindnessdaily.hq`).

Publier ne suffit pas : sans soumission le clip n'est **pas tracké**. Fiche → `Upload Clip` →
coller l'URL **canonique** `tiktok.com/@compte/video/<id>`, jamais le lien court
`vm.tiktok.com`. La plateforme valide le compte (`✓ URL match`). **La bounty est obligatoire**,
bouton grisé sans elle, et le choix ne se rattrape pas. Statut : `TRACKING` + badge `Under 1K`.

## Règles qui contraignent l'automatisation

- « low-quality, **blatantly automated**, or low-effort posts » → retrait de la campagne.
- **Pas de doublon sur un même compte** (vise le compte, pas le réseau).
- **Audience matching — conditionnel, jamais universel.** `/docs/clippers/rules` interdit de
  soumettre à une campagne **qui exige** une audience non conforme ; les « 50 %+ anglophones »
  sont un *exemple*, pas la loi. Une campagne sans exigence affichée n'en impose aucune
  (John Malek, vérifié 01/08).
- Posts publics jusqu'au paiement — les clients revérifient après la fin de campagne.
- **Staff decisions are final.**

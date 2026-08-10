# Content Rewards (Whop) — mécanique et pièges

> Compte `Izan_Officiel` / `@messyplank36` — **pas** `Sonarezz` (clipping.net).
> Terrain reconnu le **2026-08-11**. Au-delà de 14 j : revérifier les chiffres.

## 🔴 Le clipping n'est pas sur whop.com

Une heure perdue là-dessus. Les campagnes sont sur **`contentrewards.com`**, domaine propre,
**listing public sans compte ni adhésion**. Whop ne sert qu'au paiement.

| Piège | Réalité |
|---|---|
| `whop.com/discover/app/app_QRxsQodZgK1r4D` | vue **sponsor** (« installer l'app »), rien pour un clipper |
| whop « Content Rewards », 92,9 k membres | page de vente ; une fois rejoint : *« Aucune application disponible »*. **Rejoindre ne sert à rien** (fait le 11/08, `pay_jBJug4QBRPteOK`, gratuit) |
| **`contentrewards.com/discover`** | ✅ le vrai terrain |

## Comment on est payé

**CPM** par 1 000 vues vérifiées · **minimum payout en $ par campagne** · **cap de gain par
post** · **7 % de commission** prélevés · payé tous les **7 j**, dépôt sur le solde Whop après
7 j de vérification.

🔴 **Le plancher, pas le plafond.** Minimum $2 à $2/1K = **1 000 vues par clip, sinon zéro**.
Le cap ($750 = 375 K vues sur un post) ne se déclenche jamais dans notre régime : trier dessus
optimise une contrainte inerte. *Critère retenu (Emilien, 11/08) : on joue le **volume** — mais
le volume ne paie qu'au-dessus du seuil. 50 clips × 500 vues = $0 ; 5 clips × 2 000 vues = $20.*

## Payout depuis la France — pas bloquant

Le rail est **on-chain** : `Paramètres → Portefeuille` ne propose que *« Exporter la clé du
portefeuille »*. Le solde vit dans un **portefeuille auto-hébergé**, pas dans un compte bancaire
pays-dépendant. Le pays n'intervient qu'à l'off-ramp et au KYC.
🔴 **Ne jamais cliquer « Exporter la clé »** : le compte ne peut plus utiliser Whop ensuite.

Deux verrous, à poser par Emilien seul : **passkey Whop Finance** (déclenchée par `Retirer`) puis
**vérification d'identité**. Le bouton `Vérifier` ne répond pas tant que la passkey n'existe pas.
Doc : 200+ pays · virement / mobile wallet / crypto / PayPal / Coinbase, **liste affichée selon
le pays** dans la modale de retrait (invisible avant la passkey — seul trou restant).
⚠️ Hors US, le compte bancaire doit être **dans la devise du pays** → **EUR**. Un compte USD
domicilié en France échoue.

## Les trois pièges de fiche

1. **`Requirements` ne dit que « Refer to the doc ».** Toute la contrainte est dans le Google
   Doc de campagne. Même piège de canvas que clipping.net → `docs.google.com/document/d/<ID>/mobilebasic`.
2. **Le budget affiché est un plafond théorique, pas un revenu.** CapCut : `$30 000` annoncés,
   **$698 distribués en un mois**. Lire `budget × %libre` comme une opportunité est l'erreur.
3. **`Leaderboard` et `Analytics` sont publics *avant* de rejoindre** — personne ne s'en sert.
   C'est l'avantage décisif : **mesurer une campagne avant de produire un seul clip**.
   Le ratio à calculer est `vues ÷ soumissions` (CapCut : 348 500 / 15 000 = **23 vues/clip**).
   En dessous du seuil de payout, la campagne ne paie pas la médiane — elle paie 3 personnes.

## Règles qui contraignent

- Comptes **publics** · vidéos créées **après** avoir rejoint la campagne · une vidéo = une soumission.
- **Multi-comptes autorisés**, chacun lié séparément au profil *(clipping.net l'interdit)*.
- **Audience : conditionnel, jamais universel.** CapCut exige *« focus primarily on the US market
  (70% Tier 1 audience) »*. ⚠️ **« Tier 1 » ≠ « US »** — le Tier 1 inclut couramment la France.
  Ambiguïté à lever auprès du sponsor, jamais à trancher seul.
- **Anti-automatisation plus dure que clipping.net** : *« no repetitive edits from the same video
  asset »*, *« no lazy reposts »*, *« No AI subtitles »*. Vise directement le batch d'un même rush.
- Soumettre **uniquement** via Content Rewards : *« clips submitted elsewhere will not be paid »*.

## Outillage — rien à installer

**Aucune brique GitHub n'existe** (recherche du 11/08 : 1 repo, 0 ★). Ce qui existe est
**commercial** : 5 scrapers Apify (`tactful_anvil`, `lurkapi`, `automation-lab`, `fayoussef`,
`crawlerbros`). **Ne pas payer** : le scan du listing se fait en 30 lignes de Python à partir
d'un `get_page_text` — cf. `clipping/whop-campagnes.md`. Pour ouvrir les fiches une à une en
réutilisant la session déjà authentifiée : `OpenCLI` (déjà dans `clipping/outils.md`, skills
`opencli-*` disponibles).

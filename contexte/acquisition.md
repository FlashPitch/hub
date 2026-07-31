# Acquisition — publication et auto-DM

> Compte : **`@emiliencorbineau`** (Instagram). Chaîne : vidéo → Postiz publie →
> commentaire → dm-os envoie la ressource en DM. Doctrine éditoriale : `doctrine-reseaux.md`.

## Publier via l'API Postiz

Base `https://postiz.atelierformation-ia.fr/api/public/v1` · header **`Authorization: <clé>`
brut, PAS `Bearer`** · clé dans `.secrets/postiz-api-key.txt`.

Pièges vérifiés en E2E — chacun a déjà coûté une session :

- **`post_type` = `post` ou `story`, JAMAIS `reel`.** Une vidéo verticale postée en `post`
  devient un Reel automatiquement côté Instagram.
- **`settings.__type` = `instagram-standalone`** (pas `instagram`), sinon erreur de validation.
- **Texte brut avec `\n`, jamais de HTML.** Sans balise, le texte sort verbatim (sauts de
  ligne et emoji préservés).
- **HTTP 201 ≠ publié.** Le worker fait `QUEUE → PUBLISHED` (plusieurs minutes de
  transcodage). Vérité :
  `docker exec postiz-postgres psql -U postiz-user -d postiz-db-local` →
  `SELECT state, "releaseURL" FROM "Post"`. Les logs ne montrent que `in progress`.
- **Upload navigateur plafonné à 10 Mo** → inutilisable pour un reel (~50 Mo).
  Passer par `curl -F "file=@..."` sur `/upload`, qui renvoie `{id, path}`.
- **Pas d'endpoint DELETE** dans l'API publique.

## dm-os (auto-DM sur commentaire)

**Les flows vivent sur le VPS** (`/opt/dm-os-app/`), pas en local — le local est souvent
désynchronisé, **le VPS fait foi**.

- Post déjà publié : `create-auto.mjs --media <ig_id>` (sur le VPS).
- Post programmé (pas encore d'ID IG) : `/opt/dm-os-app/watch-and-automate.mjs <plan.json>`
  en `nohup`. Il attend `PUBLISHED` puis résout le media id en **matchant le `releaseURL`
  Postiz contre les permalinks de `/me/media`** — jamais « le post le plus récent »
  (course si plusieurs posts sortent dans l'heure).
- **Mécanique contre-intuitive** : la prod tourne en `keywords: []`, `match: any`,
  `media: <id du post>` → **n'importe quel commentaire sur CE post déclenche l'envoi**. Le
  mot du CTA (« commente MOT ») est une consigne humaine, il n'a aucun rôle technique.
  Un flow *keyword* ne sert que pour une **série** pointant vers un lien unique.

⚠️ **Angle mort structurel : dm-os ne logge que les envois du robot.** Les DM envoyés à la
main depuis l'app Instagram n'apparaissent nulle part dans le journal. « Pas de trace »
≠ « pas traité » — cette confusion a produit trois diagnostics faux. Ne jamais conclure
qu'un lead a été abandonné à partir des seuls logs.

⚠️ **Aucune API Instagram ne permet de vérifier si quelqu'un te suit.** Le follow-gate ne
peut être que déclaratif. Ne pas chercher cet endpoint, il n'existe pas.

## Articles ressource Atelier

- **Créer** : `scripts/atelier-publish-article.mjs` (dans l'ancien hub) → edge function
  `insert-atelier-resource`. Ne pas écrire en base à la main, ne pas réécrire de parseur.
- **Corriger un article déjà publié** : le convoyeur ne sait que **créer**
  (`on_conflict error|suffix`). Faire un UPDATE ciblé via `mcp__lovable__query_database`,
  puis vérifier `md5(base) == md5(fichier)`.
- Les commentaires HTML **s'affichent en clair** sur les articles Atelier. Vérifier le
  rendu navigateur, pas le HTTP ni la base.

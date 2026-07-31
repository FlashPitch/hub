# Atelier Formation IA — accès et pièges

> SaaS formation vibe coding + offre accompagnement. `atelierformation-ia.fr`
> (+ `votrereceptionniste.fr`, legacy conservé, **même codebase**).
> Repo : `github.com/FlashPitch/callisto-connect-69` (privé, branche `main` — nom conservé
> pour Lovable, ne pas renommer).

## Identifiants (pas des secrets)

| Quoi | Valeur |
|---|---|
| `project_id` Lovable | `3f00e2e7-a03c-4e7f-be75-56c0d6111247` |
| Supabase ref (Atelier) | `hxgtkjvwfcuimprboftc` |
| Anon key | `.secrets/atelier-anon-key.txt` |

## Les 3 pièges qui coûtent des heures

**1. `git push` ne déploie RIEN.** Le push synchronise le *preview* ; la prod reste figée
sur l'ancien bundle jusqu'à un Publish explicite.
```
mcp__lovable__deploy_project({ project_id: "3f00e2e7-a03c-4e7f-be75-56c0d6111247", name: "callisto-connect-69" })
```
~100 s avant bascule. **Seule preuve valable** : le hash du bundle servi en prod
(`assets/index-*.js` dans le HTML) doit changer. Le `latest_commit_sha` côté Lovable ne
prouve que le preview.

**2. Pas de dashboard Supabase, pas de `service_role`.** L'Atelier tourne sur Lovable
Cloud. Ne jamais proposer « va dans Settings → API de Supabase » : ça n'existe pas ici.
Lire/écrire la DB :
```
mcp__lovable__query_database({ project_id: "3f00e2e7-…", query: "<SQL PostgreSQL>" })
```
⚠️ **C'est la prod.** Aucun `DROP` / `DELETE` / `ALTER` destructif sans OK écran d'Emilien.

**3. Les edge functions ne partent ni au push, ni au Publish.** Circuit de déploiement
séparé. Et `supabase/.temp/project-ref` du repo pointe sur un **autre** projet
(`eqqalsiiqosggflmhlta`) : un `supabase functions deploy` nu déploie au mauvais endroit —
toujours cibler le ref explicitement.

## Règles de travail

- **Modifier via le repo, jamais via le chat Lovable.** Le chat sert au diagnostic ou à
  déléguer quand ça thrash, pas à éditer à la place du code.
- Le **pricing, les offres et les chiffres bougent** : ne jamais les affirmer de mémoire.
  Les lire sur le site en prod ou en base (`query_database`).

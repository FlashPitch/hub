# Infra — accès et services

> Faits vérifiés au VPS le **2026-07-31**. Emplacements et commandes uniquement,
> **jamais une valeur de secret**. Si l'infra change, corriger ICI (adresse unique).

## VPS — un seul serveur (Hostinger)

```bash
ssh -i ~/.ssh/hostinger_n8n root@187.127.225.140      # host srv1624556, pas de password
```
Même clé pour `scp` et les tunnels (`-N -L`). Pattern : `/opt/<service>-app/` + systemd,
sauf n8n (Docker, `/docker/n8n/`).

## Services (tous vérifiés actifs)

| Service | Chemin VPS | Supervision | Log | Public |
|---|---|---|---|---|
| **dm-os** | `/opt/dm-os-app/dm-os/` | systemd `dm-os.service` + `dm-os-token-refresh.timer` | `journalctl -u dm-os.service` | — (dashboard `127.0.0.1:4380`) |
| **hermes** | `/opt/hermes-app/hermes-agent/` (venv)<br>`HERMES_HOME=/opt/hermes-app/hermes-home/` | systemd `hermes-gateway.service` | `/var/log/hermes-gateway.log` | bot `@Hermesemilienbot` |
| **postiz** | `/opt/postiz-app/postiz-docker-compose/` | Docker (`postiz`) | `docker logs postiz` | `postiz.atelierformation-ia.fr` |
| **n8n** | `/docker/n8n/` | Docker (`n8n-n8n-1`, `n8n-traefik-1`) | `docker logs n8n-n8n-1` | `n8n.atelierformation-ia.fr` |

> ⚠️ **Un seul poller à la fois** (dm-os ET hermes). Le VPS est la machine primaire, les
> daemons PC sont arrêtés. En relancer un en local = DM dupliqués (dm-os) ou
> `409 Conflict` Telegram (hermes). Ne pas lancer les `.cmd` locaux tant que le VPS tourne.

> ⚠️ Le **state de dm-os vit sur le VPS** (`/opt/dm-os-app/dm-os/state/`). Ne jamais y
> recopier un vieux state depuis le PC : doublons de traitement garantis.

## Runbook

```bash
SSH="ssh -i ~/.ssh/hostinger_n8n root@187.127.225.140"

$SSH systemctl status dm-os.service          # ou restart / journalctl -u … -f
$SSH 'cd /opt/dm-os-app/dm-os && node bin/cli.mjs status'
$SSH 'cd /opt/dm-os-app/dm-os && node bin/cli.mjs probe'     # test réel des endpoints IG
$SSH systemctl status hermes-gateway
$SSH cat /opt/hermes-app/hermes-home/gateway_state.json      # Telegram connecté ?
$SSH 'cd /opt/postiz-app/postiz-docker-compose && docker compose ps'
```

## Secrets — emplacements

`hub/.secrets/` (gitignored, jamais commité, ne jamais afficher le contenu dans le chat) :
`postiz-api-key` · `n8n-api-key` · `telegram-bot-token` · `ig-graph-token` ·
`stripe-restricted-key` · `gemini-api-key` · `gmail-app-password` · `calendly-pat` ·
`fathom-api-key` + `fathom-webhook-secret` · `atelier-anon-key` ·
`atelier-coach-secret` · `atelier-bookings-export-secret` · `cockpit-ingestion-token` ·
`youtube-oauth-postiz`.

Hors `.secrets/` : clé SSH → `~/.ssh/hostinger_n8n` · secrets hermes →
`/opt/hermes-app/hermes-home/.env` (sur le VPS) · Cloud Routines → claude.ai/code →
Settings → Environment Variables.

## L'ancien hub = le backend de prod

`C:\Users\RogStriX\Desktop\Projets Dev\claude-hub` (repo `FlashPitch/claude-hub`).
**Toujours en production, ne pas supprimer.** Le VPS le clone dans `/opt/claude-hub` et y
fait tourner 5 crons qui poussent sur GitHub :

```
*/15    emit-heartbeats.sh        2-59/15  bus-sync.sh
0 21    emit-dmos-kpis.sh         25 * *   emit-rdv-booked.sh      45 5 * *  coach-ping.sh
```

`hermes-gateway.service` et `/opt/dm-os-app/dm-os/config.mjs` le référencent aussi.
Y vivent : le Truth Engine (`os-cockpit/`, `memory/events/*.jsonl`), le wiki complet,
`life/`, et tout l'historique. **À ouvrir à la demande**, pas au démarrage.

```bash
$SSH 'tail -20 /var/log/hub-bus.log'          # santé du bus d'events
$SSH 'cd /opt/claude-hub && git log --oneline -5'
```

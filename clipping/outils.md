# Briques open source pour la chaîne de clipping

> Étoiles et dates d'activité relues via l'API GitHub le **2026-07-31**. Toutes actives
> (dernier commit < 24 h sauf mention). Seuil retenu : 1 500★ minimum, la plupart > 5 000★.

## 1. Récupérer la source

| Repo | ★ | Ce que ça fait |
|---|---|---|
| **yt-dlp/yt-dlp** | 181 557 | LA référence. Télécharge YouTube/TikTok/Twitch/1000+ sites, choix du format, sous-titres, playlists |
| jdepoix/youtube-transcript-api | 7 981 | Transcript YouTube sans API key ni navigateur — pour repérer les moments **avant** de télécharger |
| instaloader/instaloader | 13 016 | Aspiration Instagram (posts, reels, métadonnées) |

## 2. Trouver les bons moments — hors du chemin critique depuis le 01/08

> ⚠️ **Cette section a été déclassée.** Le format qui paie sur John Malek (`text-overlay meme`)
> n'extrait pas le meilleur moment d'une vidéo longue : il **assemble 3-5 plans courts** sous un
> texte, en 12-15 s. Aucun scoring de highlights n'y sert. Le pipeline réellement utilisé le
> 01/08 est `yt-dlp → ffmpeg` (`Desktop\clipping\build.py`), et il produit un clip en 2 minutes.
> Ce qui suit reste valable pour les formats **talking head / podcast**, pas pour le meme.
> Détail : `bascules.md` (01/08) et `clipping/john-malek.md`.

**Conclusion de la recherche du 2026-08-01 : il n'y a pas de solution open source mature
pour la détection de highlights.** Les repos crédibles sont soit académiques et abandonnés
(2017-2021, < 500★), soit récents et peu validés (< 1 100★). C'est précisément le maillon
que les SaaS gardent fermé — c'est là qu'est leur valeur.

À écarter d'emblée (ce sont des **générateurs**, pas des découpeurs de source) :
`ShortGPT`, `MoneyPrinter*`, `OStudi/short-video-generator-AI` — ils fabriquent un short à
partir d'un sujet, avec voix TTS et B-roll de banque. Sans rapport avec notre besoin.

Ce qui reste, avec leur vrai niveau de validation :

| Repo | ★ | Ce que ça fait | Réserve |
|---|---|---|---|
| **ClipsAI/clipsai** | 524 | Bibliothèque Python : convertit une vidéo longue en clips | actif, mais petit |
| **TaoRuijie/TalkNet-ASD** | 490 | Détection du locuteur actif — la brique du **recadrage 9:16 sur le sujet qui parle** | académique, mais c'est ce qu'utilisent les SaaS |
| FujiwaraChoki/supoclip | 1 014 | « An open-source OpusClip alternative » | même auteur que MoneyPrinter |
| Upload-Post/skill-autoshorts | 123 | Pipeline whisper → LLM → publication, **1 vidéo/jour, validation mobile, apprentissage sur l'engagement** | 123★ seulement, mais colle exactement à notre rythme |
| WyattBlue/auto-editor | 4 649 | Coupe des silences (utile, mais ce n'est pas du scoring) | — |

### Pourquoi OpusClip a échoué, et pourquoi c'est une bonne nouvelle

OpusClip score sur du **« viral » générique**. Or notre critère n'est pas générique : il est
écrit noir sur blanc dans le Google Doc de chaque campagne. John Malek veut des text-overlay
memes et sanctionne le giveaway ; Zeds Dead exige qu'on dise Toronto et pas Red Rocks ;
Lanah Cherry kicke les clips où on ne l'identifie pas.

**Aucun SaaS ne lit le Doc de campagne.** C'est structurellement hors de leur portée — et
c'est exactement ce qu'un LLM fait bien. Le scoring est donc la brique à écrire nous-mêmes :

```
yt-dlp (source) → whisperX (transcript timestampé au mot)
    → LLM qui note les segments AU REGARD DU DOC DE CAMPAGNE
    → ffmpeg (découpe + 9:16 + watermark + sous-titres)
```

Le seul morceau non trivial est le recadrage sur le locuteur → `TalkNet-ASD`. Tout le reste
est du câblage.

## 3. Transcription et sous-titres

| Repo | ★ | Ce que ça fait |
|---|---|---|
| **m-bain/whisperX** | 23 363 | Whisper avec **timestamps au mot** + diarisation — indispensable pour du sous-titre karaoké |
| SYSTRAN/faster-whisper | 24 666 | Whisper 4× plus rapide (CTranslate2) |
| ggml-org/whisper.cpp | 52 471 | Whisper en C++, tourne sans Python |
| smacke/ffsubsync | 7 808 | Resynchronise des sous-titres décalés |
| YaoFANGUK/video-subtitle-extractor | 9 272 | Extrait les sous-titres **incrustés** d'une vidéo (OCR) |

→ Avec une RTX 4080, `faster-whisper` ou `whisperX` tournent en local sans coût par minute.
C'est le poste où les SaaS facturent le plus.

## 4. Montage, encodage, watermark

| Repo | ★ | Ce que ça fait |
|---|---|---|
| **FFmpeg/FFmpeg** | 62 587 | Découpe, recadrage 9:16, watermark, burn-in de sous-titres. La brique de base |
| Zulko/moviepy | 14 819 | Pilotage de ffmpeg en Python — compositions programmatiques |
| mifi/lossless-cut | 42 521 | Découpe sans réencodage, pour le travail manuel rapide |
| nadermx/backgroundremover | 7 991 | Suppression de fond sur image et vidéo |
| calesthio/OpenMontage | 44 369 | Système de production vidéo « agentique », 12 pipelines, conçu pour être piloté par un agent IA — **à évaluer, promesse large** |

## 5. Publier

| Repo | ★ | Ce que ça fait |
|---|---|---|
| **gitroomhq/postiz-app** | 34 038 | Planification et publication multi-réseaux. **Déjà en production chez toi** (`postiz.atelierformation-ia.fr`, cf. `contexte/infra.md`) |
| inovector/mixpost | 3 473 | Alternative auto-hébergée à Buffer |

⚠️ Ces outils publient via les **API officielles**, qui exigent des comptes business et une
app validée. Pour des comptes de clipping neufs, l'accès API TikTok/Instagram est le point
de friction réel — à vérifier avant de compter dessus.

## 6. Automatiser le site (scan des campagnes)

| Repo | ★ | Ce que ça fait |
|---|---|---|
| browser-use/browser-use | 107 415 | Pilotage de navigateur par agent IA |
| **CloakHQ/CloakBrowser** | 29 460 | Chromium furtif, remplaçant direct de Playwright, passe les détections de bot |
| jackwener/OpenCLI | 27 515 | Transforme un site en CLI en réutilisant ton navigateur **déjà connecté** |
| Skyvern-AI/skyvern | 22 639 | Workflows navigateur pilotés par IA |

→ `OpenCLI` est le plus proche du besoin : réutiliser la session clipping.net déjà
authentifiée, sans re-login ni gestion de cookies. Tu as déjà les skills `opencli-*`.

## Ce que ça remplace, en euros

| SaaS | Coût typique | Remplacé par |
|---|---|---|
| OpusClip / Klap / Vizard | 20–50 $/mois | `autoclip` + `FunClip` |
| Submagic / Captions | 20–40 $/mois | `whisperX` + ffmpeg (local, RTX 4080) |
| Buffer / Later | 15–100 $/mois | **Postiz — déjà payé en hébergement** |
| Descript | 25–50 $/mois | `auto-editor` + `lossless-cut` |

## La réserve — à lire avant de tout câbler

Aucun de ces repos ne remplace un SaaS **clé en main**. Ce sont des briques : il faut
assembler yt-dlp → whisperX → autoclip → ffmpeg → Postiz, et écrire soi-même la logique de
scoring des moments. Le coût caché est le temps d'intégration, et il se paie **avant** le
premier euro encaissé.

**OpusClip a été testé et écarté** (2026-07-31) : mauvais résultats et pas adapté au
clipping de campagne. Ne pas le reproposer, ni le prendre comme étalon. La voie SaaS
« un clic » n'est donc pas un raccourci disponible ici — la stack locale n'est pas un luxe
d'optimisation, c'est le chemin par défaut.

## Liens

**Source** · yt-dlp https://github.com/yt-dlp/yt-dlp ·
youtube-transcript-api https://github.com/jdepoix/youtube-transcript-api ·
instaloader https://github.com/instaloader/instaloader

**Découpe / highlights** · autoclip https://github.com/zhouxiaoka/autoclip ·
FunClip https://github.com/modelscope/FunClip ·
auto-editor https://github.com/WyattBlue/auto-editor ·
ShortGPT https://github.com/RayVentura/ShortGPT

**Transcription / sous-titres** · whisperX https://github.com/m-bain/whisperX ·
faster-whisper https://github.com/SYSTRAN/faster-whisper ·
whisper.cpp https://github.com/ggml-org/whisper.cpp ·
ffsubsync https://github.com/smacke/ffsubsync ·
video-subtitle-extractor https://github.com/YaoFANGUK/video-subtitle-extractor

**Montage / encodage** · FFmpeg https://github.com/FFmpeg/FFmpeg ·
moviepy https://github.com/Zulko/moviepy ·
lossless-cut https://github.com/mifi/lossless-cut ·
backgroundremover https://github.com/nadermx/backgroundremover ·
OpenMontage https://github.com/calesthio/OpenMontage

**Publication** · postiz-app https://github.com/gitroomhq/postiz-app ·
mixpost https://github.com/inovector/mixpost

**Automatisation du site** · OpenCLI https://github.com/jackwener/OpenCLI ·
CloakBrowser https://github.com/CloakHQ/CloakBrowser ·
browser-use https://github.com/browser-use/browser-use ·
skyvern https://github.com/Skyvern-AI/skyvern

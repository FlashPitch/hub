# Bascules — les changements de direction

> Toutes les autres sources portent des *états*. Celle-ci porte les *transitions* : ce qui a
> changé de sens, pourquoi, et ce qui est mort avec.
>
> **Une bascule = un renversement.** Une décision qui ne renverse rien n'entre pas ici.
> Format : `DATE | AVANT → APRÈS | pourquoi | TUE:` — ce qui est tué va dans `morts.md`.
>
> ⚠️ **`TUE:` ne s'écrit jamais de mémoire** : grep le corpus, statue sur chaque résultat.
> Une nouvelle règle posée sans enterrer l'ancienne = la boucle de régression du 17/07.

---

**04/10 · Hub : quatre projets actifs → un seul, le PMS conciergerie** — proposition d'un
associé le 03/10 : il tient une conciergerie et vend, Emilien construit. Décision d'Emilien le
04/10 : « tous mes projets sont en pause, c'est lui mon unique projet ».
**TUE:** Atelier, Contenu, Clients locaux et Clipping comme *projets actifs* (table de
`CLAUDE.md`) · la restauration de content-machine comme chantier en cours
(`maintenant/contenu.md`) · « le trafic remontera quand la cadence reprendra » comme attente
(`maintenant/atelier.md`) : aucune reprise n'est planifiée · le déblocage Whop comme tâche en
attente (`maintenant/clipping.md`).
*En pause, pas morts : rien ne va dans `morts.md`. Les quatre `maintenant/` restent datés du
31/07 et du 11/08, donc périmés et le disant. Rien n'est coupé en prod (dm-os, hermes, crons).*

**01/08 · Clipping : scoring de highlights → montage de memes multi-plans** — en analysant la
banque du sponsor John Malek (50 MP4), le format qui paie n'extrait rien d'une vidéo longue :
il assemble 3-5 plans courts sous un texte, en 12-15 s. Le « maillon manquant » identifié la
veille ne manquait pas — il était hors-sujet. Pipeline réel : `yt-dlp → ffmpeg`, 2 min/clip.
**TUE:** le scoring de moments comme *maillon manquant prioritaire* (`clipping/outils.md` §2,
déclassée, et sa « réserve » finale) · `autoclip`/`FunClip`/`clipsai` sur le chemin critique ·
whisperX comme brique obligatoire du clipping *(il sert encore aux sous-titres)*.
*Le scoring survit pour talking head et podcast — il n'est plus la priorité.*

**31/07 · Contexte : ancien hub → celui-ci** — 9 sources concurrentes, 69 KB au démarrage,
45 % de faits périmés. **TUE:** l'injection de l'ancien `CLAUDE.md` + `MEMORY.md` · le Truth
Engine comme source d'état · os-cockpit / PASSERELLE / agentic-os comme cerveau.
*L'ancien hub reste en prod (VPS, dm-os, hermes, crons) — il devient l'archive.*

**31/07 · content-writer → content-machine restauré** *(EXÉCUTÉ le 01/08, commit `9b4ca090`)* —
le pipeline bout-en-bout avait été démonté : 7 étapes manuelles au lieu d'une commande.
**TUE:** la découpe « 3 skills autonomes, pas d'orchestrateur » · le **jury adversarial** ·
le test des 3 questions comme gate · `content-writer` (absorbé, archivé) · l'ancienne veille
(15 `gh search` + 5 WebSearch) · le chemin `wiki/5-RESSOURCES/hooks-bank/` (fantôme).
*Le BOFU survit (décision d'Emilien du 01/08) : jugé aux DM/RDV, jamais au reach.*
⚠️ **Le motif du 31/07 était en partie faux** : le « ÷6 de reach » comparait des moyennes
polluées par des virals (médianes réelles : mars 1 454 · juin 2 340 · juillet 1 520). Le
démontage du pipeline coûte de la **cadence**, pas du reach — le 17-19/07 fait 11 137 / 5 264 /
4 478 avec le pipeline déjà démonté. La rupture du 23/07 est réelle (médiane 2 075 → 560) mais
elle est confondue avec le retrait du CTA « commente [MOT] » : 100-298 commentaires avant,
0-22 après.

**26/07 · PASSERELLE : chantier actif → arrêté** — verdict à l'usage ; la paralysie venait du
statusLine ccusage, pas du hub. **TUE:** PASSERELLE comme socle unifié à finir.

**17/07 · DA `@emiliencorbineau` : marque par défaut → page blanche (opt-in)** — 3ᵉ
aller-retour en 17 jours, reverté le jour même. **TUE:**
`feedback_video_comme_atelier_da_verrouillee_2026_07_01` · le point 1 de
`feedback_doctrine_contenu_da_1x1_leads_2026_07_09`. *Ne jamais re-promouvoir la DA de marque
en défaut en relisant une version antérieure.*

**16/07 · Atelier : offre unique 197€ → Accompagnement 990€ devant** — le 197€ seul ne vendait
plus. **TUE:** « offre unique 197€ » comme offre principale · la page `/accompagnement`
legacy. *Le 197€ survit en option « je fais seul ».*

**10/07 · Contenu : content-machine → 3 skills autonomes** — scripts jugés nuls.
⚠️ **EN COURS DE REVERT** (voir 31/07) : c'est la cause mesurée de l'arrêt de production —
elle a supprimé les étapes Veille et Choix-du-sujet.

**04/07 · Auto-DM : ManyChat → dm-os** — reprise en main, 22 automations migrées.
**TUE:** ManyChat en prod · le skill `manychat-create-auto-dm` comme chemin normal.

**29/06 · Atlas : actif → mort** — pas de marché. **TUE:** la fiche, 13 facts, toute mention
d'Atlas comme cible ou produit à relancer.

**29/06 · Atelier : 87€/mois + 1190€ + 29€ → offre unique 197€** — trop d'offres.
**TUE:** tous les prix antérieurs.

**10/06 · Motion : motion-engine → HyperFrames** — V3 validée. **TUE:** motion-engine · Remotion.

**19/05 · Atelier : 47€/mois → 87€/mois + 197€ à vie** — repricing. **TUE:** le 47€.

**11/05 · Contenu : analytics référence → analytics prescriptif → REVERT** — une semaine de
déclin, hooks formulaïques. **TUE:** les patterns W1-W7 et les 6 règles d'or comme checklist.
🔴 **RÉCIDIVE le 31/07** : `content-writer` porte 40 formulations prescriptives sur 251 lignes
(+53 % de densité vs content-machine). *Leçon écrite deux fois, jamais tenue — motif n°1 à
surveiller.*

**17/04 · VR : SaaS en dev → module pédagogique Atelier** — arrêt du dev.
**TUE:** VR comme produit, tout backlog de dev VR.

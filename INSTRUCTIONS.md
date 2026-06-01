# Carrousels LinkedIn ReForm — charte éditoriale

Ce dossier génère des **carrousels LinkedIn** au format ReForm éditorial
(noir & blanc, typographie pure) à partir du texte d'un post.
Le moteur encode toute la mise en forme : on ne décrit que le **contenu**.

---

## Pour Cowork — consigne de dossier

### A. Générer le carrousel

Quand on te demande de créer un carrousel à partir d'un post (souvent un lien
Notion ou un texte collé) :

1. **Récupère le texte du post.** Si c'est un lien Notion, lis la page via le
   connecteur Notion. Repère le contenu, le hook, les hashtags.
2. **Découpe le propos** en slides en suivant la grammaire ci-dessous
   (couverture → intro → développement → résumé → clôture). Vise 7 à 10 slides.
   Préserve le ton et les formules du post ; ne réécris pas inutilement.
3. **Copie `exemple_vieilles_casseroles.py`** sous un nouveau nom
   (ex. `carrousel_<sujet>.py`) et remplace le contenu du dict `DECK`
   sans changer la structure. Mets à jour `theme_meta`, `out`, et les `tag`.
4. **Lance le script** : `python3 carrousel_<sujet>.py`.
   Le PDF apparaît dans ce dossier.
5. **Rends le PDF.** Ne modifie jamais `carrousel_engine.py` ni les fichiers logo.

### B. Publier sur LinkedIn (uniquement si on te le demande)

La publication est **assistée**, jamais autonome. Enchaîne ainsi :

6. **Demande le texte d'introduction du jour — et attends-le.**
   Ce texte est **toujours écrit par l'humain** : il dépend de l'humeur du jour.
   **Ne le rédige jamais toi-même, n'en propose pas de version, ne le complète pas.**
   Pose simplement la question (ex. « Quel texte d'intro pour aujourd'hui ? ») et
   patiente jusqu'à ce que l'humain te le donne.
7. **Prépare le post dans le navigateur (Chrome).** Ouvre LinkedIn dans la
   session déjà connectée de l'humain, démarre un post de type **« document »**,
   téléverse le PDF du carrousel, puis colle **exactement** le texte d'intro fourni.
8. **Arrête-toi là.** **Ne clique jamais sur « Publier ».** Préviens l'humain que
   tout est prêt, et laisse-le **relire et publier lui-même**.

Règles de sécurité, non négociables :
- Ne saisis **aucun mot de passe** ; l'humain reste connecté de lui-même.
- N'utilise **pas** l'API LinkedIn pour ce flux (la publication de carrousels PDF
  sur profil personnel y est restreinte / non fiable) — passe par le navigateur.
- Réserve ce flux à un usage **ponctuel** (quelques posts/semaine). L'interface
  LinkedIn change parfois : si une étape échoue, décris le blocage plutôt que de forcer.

---

## La charte en 30 secondes

- **Palette stricte** : noir `#0A0A0A` sur blanc cassé `#FAFAF7`, et l'inverse.
  **Aucune couleur d'accent. Aucune décoration** (pas de formes, d'icônes, d'émojis).
- **Typographie** : **Fraunces** (serif éditorial) pour titres et corps ;
  **JetBrains Mono** pour la pagination, les eyebrows, la méta et le footer.
- **Italiques** : réservées aux **mots-clés conceptuels** d'un titre (`<em>…</em>`).
- **Rythme** : on alterne slides claires et sombres au fil du swipe (`"dark": True`).
- **Format** : 1080 × 1350 px (ratio 4:5).
- Tout repose sur la typographie, les contrastes de graisse et les fines lignes
  de séparation — jamais sur un ornement.

---

## Les types de slides (`"type"`)

| Type | Usage | Champs principaux |
|------|-------|-------------------|
| `cover` | Couverture | `eyebrow`, `title`, `lead`, `count` (« → 8 SLIDES ») |
| `quote` | Slide-citation (gros guillemet) | `title`, `lead` |
| `statement` | Affirmation forte | `eyebrow`, `eyebrow_kind`, `title`, `lead`, `lead_italic` |
| `rows` | Rangées étiquetées (label + nom + desc) | `eyebrow`, `title`, `rows` |
| `list` | Liste à chiffres romains (i. ii. iii.) | `eyebrow`, `title`, `items` |
| `cta` | Titre + lead + appels à l'action | `eyebrow`, `title`, `lead`, `cta` |
| `closing` | Clôture minimale, un seul titre centré | `title` |

Champs communs : `dark` (booléen), `tag` (libellé court mono, repris en haut
et bas à droite). `eyebrow_kind` vaut `"bar"` (barre verticale), `"line"`
(trait horizontal) ou `"dash"` (tiret —).

### Mise en forme du texte
- Mot-clé en italique : `<em>mot</em>`
- Gras / emphase : `<strong>mot</strong>`
- Retour à la ligne dans un titre : `<br>`
- Guillemets français `«  »`, point médian `·`, flèche `→`, tiret cadratin `—` admis.
- **Proscrits** : émojis, puces (•), étoiles (★), symboles décoratifs.

---

## Fichiers du dossier

- `carrousel_engine.py` — le moteur (charte + rendu). **Ne pas modifier.**
- `exemple_vieilles_casseroles.py` — exemple complet à copier pour chaque post.
- `reform_logo_black.png` / `reform_logo_white.png` — logo détouré (clair / sombre).
- `INSTRUCTIONS.md` — ce fichier.

### Remplacer le logo
Les deux PNG ont été extraits d'un ancien PDF. Pour une meilleure netteté,
remplace-les par tes exports officiels — en gardant **exactement** les mêmes
noms de fichiers, un fond **transparent**, le logo **noir** pour `…_black.png`
et **blanc/crème** pour `…_white.png`.

---

## Installation (une fois)

Le rendu utilise un navigateur sans interface (Chromium via Playwright) et les
polices Google Fonts (connexion requise au premier rendu).

```bash
pip install playwright pypdfium2 pillow
playwright install chromium
```

Puis, pour générer un carrousel :

```bash
python3 exemple_vieilles_casseroles.py
```

---

> Charte éditoriale ReForm — réservée aux contenus de fond (notes, carrousels,
> livres blancs). Pour la communication courte et ludique, utiliser la charte
> ReForm signature (couleurs + illustrations), pas celle-ci.

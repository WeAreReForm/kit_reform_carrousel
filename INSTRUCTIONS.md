# Carrousels LinkedIn ReForm — charte éditoriale

Ce dossier génère des **carrousels LinkedIn** au format ReForm éditorial
(noir & blanc, typographie pure) à partir du texte d'un post.
Le moteur encode toute la mise en forme : on ne décrit que le **contenu**.

---

## Pour Claude Code — consigne de dossier

### A. Générer le carrousel

Quand on te demande de créer un carrousel à partir d'un post (souvent un lien
Notion ou un texte collé) :

1. **Récupère le texte du post.** Si c'est un lien Notion, lis la page via le
   connecteur Notion. Repère le contenu, le hook, les hashtags.
2. **Découpe le propos** en slides en suivant la grammaire ci-dessous
   (couverture → intro → développement → résumé → clôture). Vise 7 à 10 slides.
   Préserve le ton et les formules du post ; ne réécris pas inutilement.
3. **Crée le script daté dans `publies/AAAA/MM/`.** Copie la structure de
   `exemple_vieilles_casseroles.py` sous le nom `AAAA-MM-JJ_sujet-en-kebab-case.py`
   (date du jour, sans accents). Remplace le dict `DECK` sans changer la structure ;
   mets à jour `theme_meta`, les `tag`, et `out` (même nom daté, en `.pdf`). Ajoute
   le **bootstrap de chemin** (3 niveaux au-dessus = racine du repo) pour retrouver
   `carrousel_engine.py`.
4. **Lance le script** via Bash : `python3 publies/AAAA/MM/AAAA-MM-JJ_sujet.py`.
   Le PDF apparaît dans `publies/AAAA/MM/`.
5. **Nettoie et livre le PDF.** Supprime le `.html` intermédiaire. Annonce le
   chemin du PDF. Ne modifie jamais `carrousel_engine.py` ni les fichiers logo.

### B. Publication — hors process

La **publication sur LinkedIn est manuelle et reste entièrement à l'humain.**
Claude Code **ne publie pas, ne prépare pas le post, n'ouvre pas le navigateur,
ne touche pas à LinkedIn.** Le rôle de Claude Code s'arrête au PDF généré, nommé et
rangé. L'humain récupère le PDF et publie lui-même, quand et comme il le souhaite.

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

## Bootstrap de chemin (scripts dans publies/)

Tout script archivé dans `publies/AAAA/MM/` doit inclure ce bloc en tête :

```python
import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render
```

Utiliser `render(DECK, keep_html=True)` pour éviter l'erreur `os.remove` sur
dossier monté. Supprimer ensuite le `.html` manuellement (ou via Bash).

---

> Charte éditoriale ReForm — réservée aux contenus de fond (notes, carrousels,
> livres blancs). Pour la communication courte et ludique, utiliser la charte
> ReForm signature (couleurs + illustrations), pas celle-ci.

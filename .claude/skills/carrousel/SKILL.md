---
name: carrousel
description: Crée un carrousel LinkedIn au format éditorial ReForm (noir & blanc, typographie pure) à partir d'un post. Déclenche quand l'utilisateur tape /carrousel, "crée un carrousel", "génère un carrousel", "nouveau carrousel LinkedIn", ou fournit un lien Notion de post LinkedIn. Lance immédiatement le workflow complet sans attendre d'autres instructions.
---

# Carrousel ReForm

## Contexte

Répertoire de travail : `kit_reform_carrousel/`
Moteur : `carrousel_engine.py` — ne jamais modifier.
Template de référence : `exemple_vieilles_casseroles.py`
Charte éditoriale complète : `INSTRUCTIONS.md`

## Workflow

### 1. Récupérer le contenu

- Lien Notion fourni → lire la page via le connecteur Notion MCP. Récupérer le contenu, le hook, les hashtags.
- Texte collé → l'utiliser directement.
- Rien fourni → demander : "Donne-moi le lien Notion ou colle le texte du post."

### 2. Lire les références

Lire `INSTRUCTIONS.md` et `exemple_vieilles_casseroles.py` avant de découper.

### 3. Découper en slides

Grammaire : `cover → quote ou statement → développement → résumé → closing`
Viser 7 à 10 slides. Préserver le ton du post, ne pas réécrire inutilement.
Types disponibles : `cover`, `quote`, `statement`, `rows`, `list`, `cta`, `closing`

### 4. Créer le script

- Chemin : `publies/AAAA/MM/AAAA-MM-JJ_sujet-kebab.py` (date du jour)
- Copier la structure de `exemple_vieilles_casseroles.py`
- Mettre à jour `theme_meta`, `tag`, `out` (même nom daté en `.pdf`)
- `out` = chemin relatif depuis la racine du repo vers le PDF
- Ajouter le bootstrap de chemin en tête :

```python
import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render
```

- Utiliser `render(DECK, keep_html=True)` (pas `render(DECK)`)

### 5. Checklist de conformité (avant génération)

- [ ] Tous les types de slides sont valides
- [ ] Pas de couleur d'accent (seulement `#0A0A0A` / `#FAFAF7`)
- [ ] Alternance dark/light cohérente sur l'ensemble du deck
- [ ] Pas d'émojis, puces `•`, ni étoiles `★`
- [ ] `<em>` réservé aux mots-clés conceptuels dans les titres
- [ ] `out` pointe vers `publies/AAAA/MM/AAAA-MM-JJ_sujet.pdf`
- [ ] Bootstrap de chemin présent en tête du script

### 6. Générer le PDF

```bash
python3.11 publies/AAAA/MM/AAAA-MM-JJ_sujet.py
```

### 7. Nettoyer et livrer

Supprimer tout `.html` résiduel dans `publies/`.
Annoncer : « Carrousel prêt — `publies/AAAA/MM/AAAA-MM-JJ_sujet.pdf` »

## Règles non négociables

- Ne jamais modifier `carrousel_engine.py` ni les fichiers logo.
- Ne pas publier, ne pas préparer le post LinkedIn, ne pas ouvrir le navigateur.
- Les `.html` intermédiaires ne sont pas conservés.
- Utiliser `python3.11`, pas `python3`.

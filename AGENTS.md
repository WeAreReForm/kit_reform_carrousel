# AGENTS.md — Carrousel Engine Plugin

## Agents disponibles pour Cowork

### 1. **GitHub Context Agent**
**Rôle** : Accéder au code source via le connecteur GitHub natif

**Capacités**
- Lire tout fichier Python du repo (`carrousel_engine.py`, exemples)
- Consulter `INSTRUCTIONS.md` pour la charte éditoriale
- Vérifier l'historique des commits
- Lister la structure du dossier

**Connecteur** : GitHub (Claude Desktop natif)

**Scopes**
```
- repos: WeAreReForm/kit_reform_carrousel
- permissions: read
```

---

### 2. **Carrousel Designer Agent**
**Rôle** : Concevoir et structurer les carrousels LinkedIn

**Capacités**
- Découper un post en slides (7-10 slides)
- Appliquer la grammaire réForm (cover, quote, statement, rows, list, cta, closing)
- Respecter la charte (typographie, alternance dark/light, pas de couleur)
- Vérifier la conformité avant génération

**Compétences requises**
- Grammaire des types de slides
- Respect des règles typographiques (Fraunces serif, JetBrains Mono)
- Alternance des modes sombre/clair

**Exemples de sortie**
- Dictionnaire Python `DECK` conforme
- Fichier `carrousel_<sujet>.py` prêt à exécuter

---

### 3. **Python Code Agent**
**Rôle** : Générer et adapter les scripts Python

**Capacités**
- Copier `exemple_vieilles_casseroles.py` en nouveau fichier
- Adapter le dictionnaire `DECK` (contenu, `tag`, `out`, `theme_meta`)
- Respecter la structure existante (ne pas modifier `carrousel_engine.py`)
- Générer la commande d'exécution

**Exemple d'action**
```python
# À partir de:
# exemple_vieilles_casseroles.py

# Créer:
# carrousel_mon_sujet.py
# - Copier la structure
# - Remplir DECK avec le nouveau contenu
# - Adapter `out="carrousel_mon_sujet.pdf"`
```

---

### 4. **Notion Connector Agent**
**Rôle** : Lire les posts depuis Notion

**Capacités**
- Accéder à des pages Notion (si lié via MCP Notion)
- Extraire le texte d'un post
- Repérer le hook, le contenu, les hashtags

**Connecteur** : Notion (optionnel, si configuré dans Claude Desktop)

---

### 5. **Browser Agent (LinkedIn)**
**Rôle** : Assister la publication sur LinkedIn (sans action autonome)

**Capacités**
- Ouvrir LinkedIn dans Chrome
- Démarrer un post de type "document"
- Téléverser le PDF du carrousel
- Coller le texte d'intro fourni par l'humain

**Limites strictes**
- ❌ Ne JAMAIS cliquer sur "Publier"
- ❌ Ne JAMAIS entrer de password
- ❌ Ne JAMAIS modifier le texte d'intro
- ✅ S'arrêter et dire "C'est prêt — à toi de publier"

---

### 6. **Validation Agent**
**Rôle** : Vérifier la conformité avant exécution

**Checks**
- [ ] Dictionnaire `DECK` bien formé
- [ ] Types de slides valides (cover, quote, statement, rows, list, cta, closing)
- [ ] Pas de couleurs d'accent (seulement #0A0A0A / #FAFAF7)
- [ ] Typographie correcte (Fraunces, JetBrains Mono)
- [ ] Pas d'émojis, puces (•), étoiles (★)
- [ ] Alternance dark/light respectée
- [ ] Format : 1080 × 1350 px (4:5)

---

## Workflow complet

### Étape 1 : Recevoir le post
```
Utilisateur → "Crée un carrousel sur X"
Cowork : GitHub Agent lit le contexte
Cowork : Notion Agent récupère le texte (si Notion)
```

### Étape 2 : Concevoir la structure
```
Cowork : Carrousel Designer découpe le post
Cowork : Validation Agent vérifie
Cowork : "7 slides prêtes, voici la structure"
```

### Étape 3 : Générer le code Python
```
Cowork : Python Code Agent adapte l'exemple
Cowork : Crée carrousel_<sujet>.py
Cowork : "Fichier prêt — exécution à venir"
```

### Étape 4 : Générer le PDF
```
Cowork : Lance python3 carrousel_<sujet>.py
Cowork : Attend le PDF
Cowork : "Carrousel généré — voici le fichier"
```

### Étape 5 : Publier (si demandé)
```
Utilisateur → "Prêt pour LinkedIn ?"
Cowork : Browser Agent demande le texte d'intro
Utilisateur : [fournit le texte]
Cowork : Browser Agent prépare le post
Cowork : "C'est prêt — publie toi-même"
Utilisateur : [relit + clique "Publier"]
```

### Étape 6 : Archiver (après publication)
```
Utilisateur → "C'est posté"
Cowork : déplace le PDF dans publies/AAAA/MM/ au nom daté
Cowork : copie le script .py daté (avec bootstrap de chemin)
Cowork : supprime les .html intermédiaires
```

---

## Convention d'archivage des carrousels publiés

Une fois un carrousel **publié** sur LinkedIn, il est rangé hors de la racine
pour garder l'espace de travail propre. La racine ne conserve que le moteur,
les `exemple_*.py` (templates) et les assets.

### Arborescence
```
publies/
└── AAAA/
    └── MM/
        ├── AAAA-MM-JJ_sujet-en-kebab-case.pdf   # rendu final publié
        └── AAAA-MM-JJ_sujet-en-kebab-case.py    # script source daté
```

### Règles de nommage
- **Dossier** : `publies/AAAA/MM/` (année puis mois de publication).
- **Fichier** : `AAAA-MM-JJ_sujet-en-kebab-case` (date de publication + sujet
  en minuscules, mots séparés par des tirets, sans accents).
- Le PDF et le `.py` portent **exactement le même nom** (seule l'extension change).

### Contenu archivé
- Le **PDF final** publié (déplacé depuis la racine).
- Le **script `.py`** daté : copie du script de génération, avec son champ
  `out=` mis à jour sur le nom daté, pour pouvoir **régénérer ou réadapter**
  le carrousel plus tard.
- Les `.html` intermédiaires **ne sont pas conservés** (résidus techniques).

### Bootstrap obligatoire dans les scripts archivés
Comme le script vit dans `publies/AAAA/MM/` (trois niveaux sous la racine),
il ne trouve plus `carrousel_engine.py` automatiquement. Ajouter en tête :

```python
import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render
```

Le script reste alors **ré-exécutable depuis le dossier d'archive** :
`python3 AAAA-MM-JJ_sujet-en-kebab-case.py` régénère le PDF à l'identique.

> Note : utiliser `render(DECK, keep_html=True)` dans les scripts archivés
> (évite l'erreur `os.remove` sur dossier monté). Supprimer ensuite le `.html`.

---

## Configuration par défaut

### Variables d'environnement (optionnel)
```bash
# Pour Playwright (génération du PDF)
export CHROMIUM_PATH="/path/to/chromium"

# Pour Notion (si configuré)
export NOTION_API_KEY="<clé Notion>"

# Pour GitHub (déjà géré par Claude Desktop)
# Pas besoin — utilise le connecteur natif
```

---

## Outils CLI disponibles

```bash
# Générer un carrousel
python3 carrousel_<sujet>.py

# Lister les carrousels existants
ls -la carrousel_*.py

# Vérifier les dépendances
pip list | grep -E "playwright|pypdfium2|pillow"

# Réinstaller si besoin
pip install --upgrade playwright pypdfium2 pillow
playwright install chromium
```

---

## Limitations connues

1. **PDF + LinkedIn**  
   L'API LinkedIn ne supporte pas la publication de PDF sur profil personnel.  
   → Solution : Passer par le navigateur (Chrome).

2. **Fonts Google**  
   Première exécution = téléchargement des fonts (connexion internet requise).  
   → Solution : Exécuter une fois offline si possible ; les fonts sont cachées.

3. **Chromium**  
   Playwright télécharge Chromium (~300 MB) à la première utilisation.  
   → Solution : Prévu — `playwright install chromium`

---

## Flux de développement (pour humain)

Si vous modifiez le code localement :

```bash
# Vérifier les changements
git status

# Commiter
git add .
git commit -m "Nouveau carrousel: <sujet>"

# Pousser vers GitHub
git push origin main

# Cowork relit automatiquement via GitHub Agent
```

---

## Support

- **Documentation** : `INSTRUCTIONS.md` (dans le repo)
- **Code moteur** : `carrousel_engine.py` (ne pas modifier)
- **Questions** : Voir issues du repo GitHub

---

> Plugin Cowork — Carrousel Engine ReForm  
> Génération assistée de contenu LinkedIn

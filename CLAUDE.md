# Cowork Plugin — Carrousel Engine (ReForm)

## Vue d'ensemble

Ce plugin Cowork fournit un **contexte GitHub** complet pour l'outil de génération de carrousels LinkedIn ReForm.

**Repo GitHub** : [WeAreReForm/kit_reform_carrousel](https://github.com/WeAreReForm/kit_reform_carrousel)

---

## Configuration GitHub

### Connecteur
- **Type** : GitHub natif (Claude Desktop)
- **Accès** : Lecture complète du code
- **Scope** : `WeAreReForm/kit_reform_carrousel`

### Permissions accordées à Cowork
- ✅ Lire tout le code source Python
- ✅ Consulter la structure des fichiers
- ✅ Accéder à `INSTRUCTIONS.md` pour comprendre la charte
- ✅ Lire les exemples (`exemple_vieilles_casseroles.py`, `exemple_ia_chat_agents_automatisations.py`)
- ✅ Consulter les assets (logos, PDF)

---

## Architecture du projet

```
kit_reform_carrousel/
├── carrousel_engine.py         # Moteur de rendu (LECTURE SEULE)
├── exemple_vieilles_casseroles.py    # Template à copier
├── exemple_ia_chat_agents_automatisations.py
├── INSTRUCTIONS.md             # Charte éditoriale réForm
├── reform_logo_black.png       # Logo noir
├── reform_logo_white.png       # Logo blanc
└── .git/                       # Historique GitHub
```

---

## Cas d'usage pour Cowork

### 1. Créer un carrousel à partir d'un post
- Lire le texte du post (Notion ou URL)
- Découper en slides suivant la grammaire réForm
- Copier un exemple Python
- Générer le carrousel via `python3 carrousel_<sujet>.py`

### 2. Vérifier la conformité
- Vérifier que la structure suit la charte (typographie, alternance dark/light)
- Consulter `INSTRUCTIONS.md` pour les règles de type de slide

### 3. Assister la publication LinkedIn
- Préparer le PDF dans le navigateur
- **NE JAMAIS** cliquer sur "Publier" — laisser l'humain valider

---

## Points clés pour Cowork

⚠️ **Règles non négociables** (voir INSTRUCTIONS.md)
- Ne modifier JAMAIS `carrousel_engine.py`
- L'intro LinkedIn est TOUJOURS écrite par l'humain (ne pas proposer de version)
- Publication : seulement via navigateur, jamais API LinkedIn
- Pas de password ; l'utilisateur reste connecté

---

## Installation (une seule fois)

```bash
pip install playwright pypdfium2 pillow
playwright install chromium
```

---

## Intégration MCP (Claude Desktop)

Pour que Cowork accède au repo GitHub :

1. **Assurez-vous que le connecteur GitHub est activé** dans Claude Desktop
   - Paramètres → Connecteurs → GitHub (doit être "Connecté")

2. **Le plugin Cowork accède automatiquement à** :
   - Code source via MCP GitHub
   - Historique des commits
   - Structure du dossier

3. **Si vous modifiez localement**, synchronisez avec GitHub :
   ```bash
   git add .
   git commit -m "Nouveau carrousel: <sujet>"
   git push origin main
   ```

---

## Flux typique (step-by-step)

### Créer un carrousel
1. Utilisateur : « Crée un carrousel sur [sujet] »
2. Cowork : Lire le contexte via GitHub
3. Cowork : Découper en slides
4. Cowork : Générer Python et PDF
5. Cowork : « Carrousel prêt — voici le PDF »

### Publier sur LinkedIn
1. Utilisateur : « Prêt à publier ? »
2. Cowork : « Quel texte d'intro ? »
3. Utilisateur : [fournit le texte]
4. Cowork : Prépare le post dans Chrome (document + PDF + texte)
5. Cowork : « C'est prêt — à toi de publier »
6. Utilisateur : [relit et publie]

---

## Fichiers importants

| Fichier | Rôle | Modifiable ? |
|---------|------|-------------|
| `INSTRUCTIONS.md` | Charte éditoriale | Non (consulter) |
| `carrousel_engine.py` | Moteur de rendu | ❌ JAMAIS |
| `exemple_vieilles_casseroles.py` | Template | ✅ (copier, adapter) |
| `reform_logo_*.png` | Assets | ✅ (remplacer si meilleure qualité) |
| Nouveaux `carrousel_*.py` | Vos carnets | ✅ (créer, modifier) |

---

## Support GitHub

- **Remote** : `https://github.com/WeAreReForm/kit_reform_carrousel.git`
- **Branch principal** : `main`
- **Contact** : voir repo

---

> Configuration Cowork pour plugin Carrousel ReForm — génération de contenu LinkedIn assistée

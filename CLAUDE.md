# Carrousel Engine ReForm — Claude Code

## Vue d'ensemble

Ce repo génère des **carrousels LinkedIn** au format éditorial ReForm (noir & blanc,
typographie pure) à partir du texte d'un post.

Claude Code travaille **directement dans ce dossier local**. Il lit les fichiers,
écrit les scripts Python, exécute la génération et range les PDF — sans passer
par GitHub ou par un connecteur externe.

---

## Workflow

Le workflow complet (découpage, script, génération, livraison) est défini dans
le skill **`/carrousel`** (`.claude/skills/carrousel/SKILL.md`). C'est la **source
unique** : ne pas dupliquer le workflow ici. Toute évolution du process se fait
dans le skill.

Déclenchement : `/carrousel`, « crée un carrousel », ou un lien Notion de post.

---

## Architecture

```
kit_reform_carrousel/
├── carrousel_engine.py                    # Moteur de rendu — NE JAMAIS MODIFIER
├── exemple_vieilles_casseroles.py         # Template de référence
├── exemple_ia_chat_agents_automatisations.py
├── INSTRUCTIONS.md                        # Charte éditoriale complète
├── AGENTS.md                              # Pointeur vers ce fichier (standard multi-outils)
├── QUICK_START.md                         # Prise en main utilisateur
├── reform_logo_black.png
├── reform_logo_white.png
├── .claude/
│   └── skills/carrousel/SKILL.md          # Workflow complet — source unique
└── publies/
    └── AAAA/
        └── MM/
            ├── AAAA-MM-JJ_sujet.pdf
            └── AAAA-MM-JJ_sujet.py
```

---

## Règles non négociables

- **Ne jamais modifier `carrousel_engine.py`** ni les fichiers logo.
- **Ne pas publier, ne pas préparer le post LinkedIn, ne pas ouvrir le navigateur.**
  Le rôle de Claude Code s'arrête au PDF généré, nommé et rangé.
- Les `exemple_*.py` restent en racine comme templates de référence — ne pas les déplacer.
- Les `.html` intermédiaires ne sont pas conservés.
- Utiliser `python3.11`, pas `python3` — Playwright est installé dans le site-packages 3.11.

---

## Convention de nommage

| Élément | Format |
|---------|--------|
| Dossier | `publies/AAAA/MM/` |
| Fichiers | `AAAA-MM-JJ_sujet-en-kebab-case.pdf` et `.py` (même nom) |
| Date | Jour de génération, sans accents |

---

## Installation (une fois)

```bash
pip install playwright pypdfium2 pillow
playwright install chromium
```

---

## Fichiers de référence

| Fichier | Rôle | Modifiable ? |
|---------|------|-------------|
| `.claude/skills/carrousel/SKILL.md` | Workflow complet | Oui — source unique du process |
| `INSTRUCTIONS.md` | Charte éditoriale complète | Non — consulter |
| `carrousel_engine.py` | Moteur de rendu | ❌ JAMAIS |
| `exemple_vieilles_casseroles.py` | Template principal | Copier, ne pas modifier |
| `reform_logo_*.png` | Assets logo | Remplacer si meilleure qualité (mêmes noms) |
| `publies/` | Archive des carrousels publiés | Générer dedans |

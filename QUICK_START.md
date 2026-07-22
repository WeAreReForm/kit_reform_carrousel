# QUICK START — Carrousel Engine ReForm avec Claude Code

## Prérequis (une fois)

```bash
pip install playwright pypdfium2 pillow
playwright install chromium
```

---

## Créer un carrousel

Ouvre Claude Code dans ce dossier et dis simplement :

```
Crée un carrousel sur [sujet ou texte du post]
```

Ou avec un lien Notion :

```
Crée un carrousel à partir de cette page : https://notion.so/...
```

Claude Code va :
1. Lire la charte dans `INSTRUCTIONS.md`
2. Découper le contenu en 7-10 slides
3. Créer `publies/AAAA/MM/AAAA-MM-JJ_sujet.py`
4. Lancer le script → PDF généré
5. Supprimer le `.html` intermédiaire
6. Annoncer le chemin du PDF

---

## Règles à retenir

| Règle | Détail |
|-------|--------|
| `carrousel_engine.py` | Ne jamais modifier |
| Publication LinkedIn | Toujours manuelle, à l'humain |
| Nommage | `publies/AAAA/MM/AAAA-MM-JJ_sujet-en-kebab-case` |
| HTML intermédiaires | Supprimés après génération |

---

## Dépannage

```bash
# Vérifier les dépendances (python3.11 — Playwright est installé là)
python3.11 -c "import playwright; print('OK')"

# Réinstaller Playwright si besoin
pip3.11 install playwright && python3.11 -m playwright install chromium

# Tester le moteur
python3.11 exemple_vieilles_casseroles.py
```

> Note : utiliser `python3.11`, pas `python3` — Playwright est dans le site-packages 3.11.

---

> Quick Start — Carrousel Engine ReForm · Claude Code

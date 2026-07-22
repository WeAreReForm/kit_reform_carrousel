import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 8,
    "theme_meta": "N° 05 — OUTILS IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": os.path.join(os.path.dirname(__file__), "2026-06-09_claude-code-vs-cowork.pdf"),
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "CLAUDE CODE VS COWORK",
         "title": "Même cerveau.<br><em>Mains</em> différentes.",
         "lead": "Cowork brûle 10× plus de tokens que Claude Code "
                 "pour produire le même résultat — voilà pourquoi.",
         "count": "→ 8 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Ce n'est pas le modèle<br>qui fait la différence.<br>C'est <em>l'architecture.</em>",
         "lead": "Claude Sonnet 4 dans les deux cas. Mais les « mains » — "
                 "la façon dont l'IA agit sur votre machine — changent tout."},

        {"type": "rows", "dark": False, "tag": "COMPARAISON",
         "eyebrow": "CINQ DIMENSIONS",
         "title": "Ce qui sépare<br>les deux <em>outils.</em>",
         "rows": [
             ("INTERFACE",   "Terminal / IDE",    "", "", "accès direct au système."),
             ("AUDIENCE",    "Développeurs",      "", "", "nécessite un setup initial."),
             ("ARCHITECTURE","Accès direct OS",   "", "", "vs sandbox isolée dans Cowork."),
             ("SÉCURITÉ",    "Flexibilité max",   "", "", "vs sandbox protégée."),
             ("COMPLEXITÉ",  "Setup requis",      "", "", "vs zéro friction dans Cowork."),
         ]},

        {"type": "statement", "dark": True, "tag": "LE CHIFFRE CLÉ",
         "eyebrow": "TOKENS", "eyebrow_kind": "bar",
         "title": "1 carrousel LinkedIn —<br><em>10×</em> plus de tokens<br>dans Cowork.",
         "lead": "Cowork : 2 000 à 5 000 tokens. "
                 "Claude Code : 200 à 500 tokens. "
                 "Même rendu final.",
         "lead_italic": False},

        {"type": "list", "dark": False, "tag": "POURQUOI",
         "eyebrow": "LES RAISONS TECHNIQUES",
         "title": "Trois causes au<br><em>surcoût</em> Cowork.",
         "items": [
             ("i.",   "Vision tokens",       "chaque action = screenshot → traitement image → réponse modèle."),
             ("ii.",  "Overhead sandbox",    "gestion d'état visuelle, détection d'erreurs par GUI."),
             ("iii.", "Temps d'exécution",   "5 min en Claude Code → 40 min dans Cowork = contexte qui s'accumule."),
         ]},

        {"type": "statement", "dark": True, "tag": "OPTIMISATION",
         "eyebrow": "CLAUDE CODE", "eyebrow_kind": "dash",
         "title": "-90 % de tokens.<br><em>Possible.</em>",
         "lead": "Context control, prompt discipline, compression mémoire — "
                 "la même tâche est passée de 47 % de contexte à 5 %.",
         "lead_italic": True},

        {"type": "rows", "dark": False, "tag": "GUIDE D'USAGE",
         "eyebrow": "QUAND UTILISER QUOI",
         "title": "Le bon outil<br>pour <em>chaque situation.</em>",
         "rows": [
             ("PROTOTYPAGE",  "Cowork",       "", "", "UX sans friction, zéro config."),
             ("PRODUCTION",   "Claude Code",  "", "", "batch, économie de tokens, orchestration."),
             ("AUTOMATISATION","Claude Code", "", "", "workflows n8n, accès OS natif."),
             ("ONE-SHOT",     "Cowork",       "", "", "tâche bureautique simple, rapide."),
         ]},

        {"type": "closing", "dark": True, "tag": "FIN",
         "title": "Même cerveau.<br><em>Meilleur ratio.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)

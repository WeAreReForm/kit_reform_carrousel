"""
2026-06-01_ia-chat-agents-automatisations.py

Carrousel éditorial ReForm publié le 2026-06-01 sur LinkedIn.
« IA Chat, agents, automatisations » — la différence entre les trois,
expliquée à un décideur via la métaphore de la cuisine.

Archive : régénère le PDF à l'identique avec
    python3 2026-06-01_ia-chat-agents-automatisations.py

Le bootstrap ci-dessous ajoute la racine du repo (où vit carrousel_engine.py)
au path, pour rester ré-exécutable depuis le dossier d'archive.
"""

import os
import sys

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 9,
    "theme_meta": "N° 03 — AUTOMATISATION IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "2026-06-01_ia-chat-agents-automatisations.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "TROIS OUTILS, TROIS USAGES",
         "title": "IA Chat, agents,<br><em>automatisations.</em>",
         "lead": "On les confond tout le temps. Pourtant, en entreprise, "
                 "choisir le mauvais outil, c'est sortir le grille-pain "
                 "pour <strong>cuire une entrecôte.</strong>",
         "count": "→ 9 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Trois mots qu'on emploie<br>comme des <em>synonymes.</em>",
         "lead": "Ils ne font pourtant pas le même travail. Toute la "
                 "différence tient à deux questions : <strong>qui décide</strong>, "
                 "et <strong>jusqu'où ça avance tout seul.</strong>"},

        {"type": "statement", "dark": False, "tag": "01 · L'IA CHAT",
         "eyebrow": "L'IA CHAT — CLAUDE, CHATGPT", "eyebrow_kind": "line",
         "title": "Le commis à qui vous<br><em>dictez chaque geste.</em>",
         "lead": "Vous restez aux fourneaux. Vous demandez, il répond — "
                 "souvent avec pertinence. Mais il <strong>n'agit jamais seul</strong> : "
                 "rien ne sort de la cuisine sans vous.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "02 · L'AGENT IA",
         "eyebrow": "L'AGENT IA", "eyebrow_kind": "line",
         "title": "Le chef à qui vous confiez<br>une <em>mission entière.</em>",
         "lead": "Vous donnez l'objectif — « assure le service ». Il choisit "
                 "ses outils, s'adapte, recommence si un plat rate. "
                 "<strong>Autonome.</strong> Très efficace si bien cadré.",
         "lead_italic": True},

        {"type": "statement", "dark": False, "tag": "03 · L'AUTOMATISATION",
         "eyebrow": "L'AUTOMATISATION", "eyebrow_kind": "line",
         "title": "Le robot de cuisine,<br><em>programmé une fois.</em>",
         "lead": "Le même geste, à l'identique, mille fois sans broncher. "
                 "Rapide et fiable. Avec un bon suivi de mise à jour, c'est "
                 "<strong>l'arme ultime</strong> en IA.",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · QUI DÉCIDE",
         "eyebrow": "EN UN COUP D'ŒIL",
         "title": "Qui tient<br>la <em>cuillère ?</em>",
         "rows": [
             ("IA CHAT", "Vous décidez",     "Le commis", "", "il répond à la demande, geste par geste. C'est vous qui pilotez."),
             ("AGENT",   "Il décide",        "Le chef",   "", "il poursuit un objectif, choisit les moyens et s'adapte."),
             ("AUTO",    "Une règle décide", "Le robot",  "", "il exécute une ou plusieurs tâches."),
         ]},

        {"type": "list", "dark": False, "tag": "DÉTAIL · LE BON OUTIL",
         "eyebrow": "LE BON OUTIL, AU BON MOMENT",
         "title": "Trois besoins, trois <em>réponses.</em>",
         "items": [
             ("i.",   "L'IA Chat",         "pour un avis, un texte, une idée — ponctuel et conversationnel."),
             ("ii.",  "L'agent",           "pour déléguer une mission qui demande des décisions."),
             ("iii.", "L'automatisation",  "pour un flux répétitif, toujours identique, à petite ou grande échelle."),
         ]},

        {"type": "statement", "dark": True, "tag": "EN RÉSUMÉ",
         "eyebrow": "LA VRAIE RECETTE", "eyebrow_kind": "dash",
         "title": "Les meilleures cuisines<br>les <em>combinent.</em>",
         "lead": "Un agent qui déclenche des automatisations ; un humain qui "
                 "garde la main sur l'IA Chat. Ce n'est pas l'un <em>ou</em> "
                 "l'autre — c'est <strong>la brigade au complet.</strong>",
         "lead_italic": True},

        {"type": "closing", "dark": False, "tag": "FIN",
         "title": "À vos <em>fourneaux.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)  # keep_html=True : évite l'erreur os.remove sur dossier monté

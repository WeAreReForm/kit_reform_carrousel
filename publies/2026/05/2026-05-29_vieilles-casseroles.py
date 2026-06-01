"""
2026-05-29_vieilles-casseroles.py

Carrousel éditorial ReForm publié le 2026-05-29 sur LinkedIn.
« De bonnes vieilles casseroles » — pourquoi l'IA la plus futuriste
cuisine encore avec des formats vieux de trente ans.

Archive : régénère le PDF à l'identique avec
    python3 2026-05-29_vieilles-casseroles.py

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
    "total": 8,
    "theme_meta": "N° 02 — AUTOMATISATION IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "2026-05-29_vieilles-casseroles.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "UNE NOTE SUR LES AGENTS IA",
         "title": "De bonnes<br>vieilles <em>casseroles.</em>",
         "lead": "Pourquoi l'IA la plus futuriste cuisine encore avec des "
                 "formats vieux de trente ans — et pourquoi c'est plutôt une bonne nouvelle.",
         "count": "→ 8 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Les IA sont de belles machines, résolument "
                  "<em>tournées vers le futur.</em>",
         "lead": "Toutes neuves, toutes « high-tech ». Mais quand on crée son "
                 "premier agent, c'est presque une séquence <strong>nostalgie</strong>."},

        {"type": "statement", "dark": False, "tag": "POUR COMMENCER",
         "eyebrow": "LA RECETTE", "eyebrow_kind": "line",
         "title": "Pour lui donner vie,<br>des formats <em>simples<br>et éprouvés.</em>",
         "lead": "Pas de magie. Juste du <strong>texte</strong> — l'ingrédient "
                 "le plus stable de toute la cuisine numérique.",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · LES 4 FORMATS",
         "eyebrow": "QUATRE VIEILLES CASSEROLES",
         "title": "Les formats qui donnent<br>vie <em>aux agents.</em>",
         "rows": [
             ("FORMAT 01", "2004",        "Markdown", "", "pour écrire des docs lisibles et versionnables."),
             ("FORMAT 02", "Années 90",   "HTML",     "", "en relais du Markdown, et pour des tableaux de bord dynamiques."),
             ("FORMAT 03", "Années 2000", "JSON",     "", "pour structurer les données : config, appels d'outils, I/O."),
             ("FORMAT 04", "Intemporel",  "PRD.md",   "", "le bon vieux cahier des charges, en texte propre."),
         ]},

        {"type": "statement", "dark": False, "tag": "LE FOND",
         "eyebrow": "POURQUOI ?", "eyebrow_kind": "line",
         "title": "Le texte : le plus<br><em>accessible</em> des outils.",
         "lead": "Le moyen le plus accessible que l'humain ait inventé pour "
                 "<strong>échanger</strong> — et donc pour <strong>progresser</strong>.",
         "lead_italic": True},

        {"type": "list", "dark": True, "tag": "DÉTAIL · 5 QUALITÉS",
         "eyebrow": "LE TEXTE, C'EST",
         "title": "Cinq qualités qui ne se <em>démodent pas.</em>",
         "items": [
             ("i.",   "Stable",        "il survit aux modes."),
             ("ii.",  "Portable",      "lisible partout."),
             ("iii.", "Léger",         "pas besoin d'usines à gaz."),
             ("iv.",  "Collaboratif",  "sans l'icône avocat dont je cherche encore le sens…"),
             ("v.",   "Documentable",  "et il garde une mémoire."),
         ]},

        {"type": "statement", "dark": False, "tag": "EN RÉSUMÉ",
         "eyebrow": "EN RÉSUMÉ", "eyebrow_kind": "dash",
         "title": "De bonnes vieilles<br>casseroles <em>qui tiennent.</em>",
         "lead": "Le futur de l'IA se construit sur des fondations bâties sur "
                 "la simplicité. Et ça, c'est plutôt rassurant.",
         "lead_italic": True},

        {"type": "closing", "dark": True, "tag": "FIN",
         "title": "Bon <em>appétit.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)  # keep_html=True : évite l'erreur os.remove sur dossier monté

import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 8,
    "theme_meta": "N° 03 — CLAUDE CODE",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · OUTILS DIGITAUX",
    "out": "publies/2026/06/2026-06-18_nouveau-langage.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "UNE NOTE SUR CLAUDE CODE",
         "title": "Claude Code :<br>la naissance d'un<br><em>nouveau langage.</em>",
         "lead": "Les commandes et les façons de s'en servir sont en train de devenir "
                 "un langage informatique à part entière.",
         "count": "→ 8 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "On compare souvent l'IA à <em>un assistant</em> qui écrit du code.",
         "lead": "Mais avec Claude Code, il se passe quelque chose de plus profond. "
                 "Les commandes deviennent un <strong>langage</strong> — "
                 "pas une interface. Un langage."},

        {"type": "statement", "dark": False, "tag": "L'ANALOGIE",
         "eyebrow": "COMME PHP OU JAVASCRIPT", "eyebrow_kind": "line",
         "title": "Ce langage sert à transformer<br>une <em>intention</em> en résultat.",
         "lead": "La différence : on ne parle pas à une machine qui exécute des instructions "
                 "au caractère près. On parle à un <strong>agent</strong>.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "LES RÈGLES",
         "eyebrow": "SANS COMPILATEUR", "eyebrow_kind": "dash",
         "title": "Pas de syntaxe officielle.<br>Pourtant, les règles <em>émergent.</em>",
         "lead": "On voit apparaître des formulations qui marchent, des idiomes, "
                 "des anti-patterns — exactement comme dans tout langage vivant.",
         "lead_italic": True},

        {"type": "rows", "dark": False, "tag": "DÉTAIL · 3 PATTERNS",
         "eyebrow": "LA GRAMMAIRE QUI ÉMERGE",
         "title": "Ce qui <em>marche</em> — et ce qui échoue.",
         "rows": [
             ("PATTERN 01", "Ce qui marche",    "Formulations", "", "objectifs clairs, contraintes explicites, étapes nommées."),
             ("PATTERN 02", "Les idiomes",       "Méthode",      "", "plan → exécution → vérification."),
             ("PATTERN 03", "Les anti-patterns", "Ce qui rate",  "", "flou, contexte incomplet, absence de critères de réussite."),
         ]},

        {"type": "list", "dark": True, "tag": "DÉTAIL · 5 MOTS",
         "eyebrow": "QUELQUES MOTS DE CE LANGAGE",
         "title": "Cinq commandes,<br>cinq <em>intentions.</em>",
         "items": [
             ("i.",   "/context", "afficher ce que l'agent a en tête."),
             ("ii.",  "/clear",   "repartir propre quand ça dérive."),
             ("iii.", "/help",    "revoir les commandes disponibles."),
             ("iv.",  "/diff",    "sortie avant/après pour valider les changements."),
             ("v.",   "/tests",   "penser vérification avant d'aller plus loin."),
         ]},

        {"type": "statement", "dark": False, "tag": "CE QUE ÇA CHANGE",
         "eyebrow": "UN NOUVEAU MÉTIER", "eyebrow_kind": "bar",
         "title": "On apprend à <em>orchestrer</em>,<br>pas seulement à coder.",
         "lead": "Découper, cadrer, contrôler, vérifier. "
                 "Ce sont les compétences du développeur Claude Code — "
                 "au-delà de la <strong>syntaxe</strong>.",
         "lead_italic": True},

        {"type": "closing", "dark": True, "tag": "FIN",
         "title": "Do you speak <em>Claude ?</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)

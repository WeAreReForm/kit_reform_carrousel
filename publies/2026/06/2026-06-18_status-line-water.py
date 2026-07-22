import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 8,
    "theme_meta": "N° 06 — IMPACT IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "publies/2026/06/2026-06-18_status-line-water.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "UNE NOTE SUR L'IMPACT DE L'IA",
         "title": "Combien d'<em>eau</em><br>ai-je consommé<br>aujourd'hui ?",
         "lead": "J'ai ajouté un compteur d'eau à ma status bar Claude Code. "
                 "Ce que j'ai découvert m'a surpris.",
         "count": "→ 8 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Les data centers<br>refroidissent leurs<br>serveurs <em>à l'eau.</em>",
         "lead": "Chaque requête envoyée à un LLM consomme de l'eau — "
                 "pas seulement de l'électricité. "
                 "Personne ne le voit. Aucun outil ne le montre."},

        {"type": "statement", "dark": False, "tag": "LE PROBLÈME",
         "eyebrow": "LE CHIFFRE INVISIBLE", "eyebrow_kind": "line",
         "title": "Une session de travail ·<br><em>plusieurs centilitres.</em>",
         "lead": "L'estimation tourne autour de 0,5 à 2 cL par requête selon le modèle. "
                 "Sur une journée de travail intensif avec Claude Code, "
                 "ça s'accumule — et personne ne comptait.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "LA SOLUTION",
         "eyebrow": "L'IDÉE", "eyebrow_kind": "dash",
         "title": "Rendre visible<br>ce qui ne <em>l'est pas.</em>",
         "lead": "Claude Code envoie un JSON riche à chaque refresh : "
                 "modèle, tokens, coût réel. "
                 "J'ai ajouté le calcul eau à partir de ces données. "
                 "Le chiffre s'affiche en bas de terminal, en temps réel.",
         "lead_italic": False},

        {"type": "rows", "dark": False, "tag": "DÉTAIL · COMMENT",
         "eyebrow": "LE CALCUL",
         "title": "Une estimation,<br>pas une <em>mesure exacte.</em>",
         "rows": [
             ("ENTRÉE",  "", "Tokens consommés",   "", "lu depuis le JSON de Claude Code."),
             ("MODÈLE",  "", "Facteur par modèle", "", "Opus consomme plus qu'Haiku."),
             ("RÉSULTAT","", "cL estimés",         "", "affiché en temps réel dans le terminal."),
             ("LIMITE",  "", "Approximation",      "", "les vrais chiffres restent opaques côté Anthropic."),
         ]},

        {"type": "list", "dark": True, "tag": "DÉTAIL · LA STATUS BAR",
         "eyebrow": "CE QU'ELLE AFFICHE",
         "title": "Sept infos — dont<br>une que personne <em>ne montrait.</em>",
         "items": [
             ("i.",   "Modèle actif",   "Opus · Sonnet · Haiku."),
             ("ii.",  "Contexte",       "barre de progression + alerte couleur."),
             ("iii.", "Coût réel",      "en euros, à chaque refresh."),
             ("iv.",  "<em>Eau consommée</em>", "en centilitres — l'indicateur inédit."),
             ("v.",   "Branche git",   "fichiers modifiés inclus."),
         ]},

        {"type": "cta", "dark": False, "tag": "RESSOURCE",
         "eyebrow": "OPEN SOURCE · MIT",
         "title": "Installable en<br><em>30 secondes.</em>",
         "lead": "Le script bash est public. "
                 "Une ligne dans votre config Claude Code — "
                 "et vous voyez enfin ce que vous consommez.",
         "cta": [
             ("→ 01", "github.com/WeAreReform/claude-code-statusline"),
             ("→ 02", "Licence MIT — fork, adapte, redistribue."),
             ("→ 03", "Compatible Sonnet, Opus et Haiku."),
         ]},

        {"type": "closing", "dark": True, "tag": "FIN",
         "title": "L'IA a un coût<br>en <em>eau.</em><br>Autant le voir."},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)

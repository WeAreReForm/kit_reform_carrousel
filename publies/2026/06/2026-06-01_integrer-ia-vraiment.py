"""
2026-06-01_integrer-ia-vraiment.py

Carrousel éditorial ReForm publié le 2026-06-01 sur LinkedIn.
Intégrer l'IA de manière opérationnelle — agents, automatisations
et montée en compétences des équipes.

Archive : régénère le PDF à l'identique avec
    python3 2026-06-01_integrer-ia-vraiment.py

Le bootstrap ci-dessous permet de relancer ce script DEPUIS le dossier
d'archive : il ajoute la racine du repo (où vit carrousel_engine.py) au path.
"""

import os
import sys

# --- bootstrap : retrouver carrousel_engine.py à la racine du repo ---
# Ce fichier vit dans publies/AAAA/MM/ ; la racine est trois niveaux au-dessus.
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 9,
    "theme_meta": "N° 04 — INTÉGRATION IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "2026-06-01_integrer-ia-vraiment.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "INTÉGRER L'IA DE MANIÈRE OPÉRATIONNELLE",
         "title": "Intégrer l'IA,<br><em>vraiment.</em>",
         "lead": "J'accompagne les organisations et les indépendant·es à passer "
                 "des essais à un <strong>système qui produit</strong> : agents, "
                 "automatisations, et montée en compétences des équipes.",
         "count": "→ 9 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Tester l'IA est facile.<br>La rendre <em>fiable</em> "
                  "l'est moins.",
         "lead": "Entre la démo qui impressionne et le système qui tient en "
                 "production, il y a un métier : <strong>cadrer, concevoir, "
                 "automatiser, former.</strong>"},

        {"type": "statement", "dark": False, "tag": "LE MÉTIER",
         "eyebrow": "MON CŒUR DE MÉTIER", "eyebrow_kind": "line",
         "title": "Concevoir des <em>workflows<br>d'agents IA.</em>",
         "lead": "Assistants, copilotes, agents spécialisés — puis les "
                 "<strong>connecter aux outils du quotidien</strong> pour qu'ils "
                 "travaillent vraiment.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "L'ADOPTION",
         "eyebrow": "PUIS SÉCURISER L'USAGE", "eyebrow_kind": "line",
         "title": "Une techno qui marche<br>ne suffit pas : <em>l'équipe<br>"
                  "doit suivre.</em>",
         "lead": "Je sécurise l'adoption par des <strong>formations orientées "
                 "cas d'usage</strong> et des livrables réutilisables qui "
                 "restent après mon passage.",
         "lead_italic": True},

        {"type": "rows", "dark": False, "tag": "DÉTAIL · CE QUE JE FAIS",
         "eyebrow": "QUATRE ACTES CONCRETS",
         "title": "Du cadrage<br>au <em>transfert.</em>",
         "rows": [
             ("ACTE 01", "Cadrage",        "Décider quoi automatiser", "", "objectifs, ROI, risques, gouvernance."),
             ("ACTE 02", "Conception",     "Construire les agents",    "", "prompts, outils, chaînes de décision, qualité."),
             ("ACTE 03", "Automatisation", "Orchestrer les flux",      "", "déclencheurs, routage, monitoring."),
             ("ACTE 04", "Formation",      "Rendre l'équipe autonome", "", "parcours, ateliers, exercices, transfert d'autonomie."),
         ]},

        {"type": "list", "dark": True, "tag": "DÉTAIL · CE QUI RESTE",
         "eyebrow": "DES LIVRABLES RÉUTILISABLES",
         "title": "Ce qui reste <em>après<br>mon passage.</em>",
         "items": [
             ("i.",   "Méthodes",  "pour reproduire ce qui marche."),
             ("ii.",  "Playbooks", "pour décider sans réinventer."),
             ("iii.", "Templates", "pour aller vite, bien."),
             ("iv.",  "Standards", "pour rester maintenable dans la durée."),
         ]},

        {"type": "statement", "dark": False, "tag": "EN RÉSUMÉ",
         "eyebrow": "MON OBJECTIF", "eyebrow_kind": "dash",
         "title": "Passer du « test IA »<br>au <em>système fiable.</em>",
         "lead": "Un système qui <strong>produit</strong> — et qui "
                 "<strong>reste maintenable.</strong> C'est tout l'écart entre "
                 "une démo et un outil de travail.",
         "lead_italic": True},

        {"type": "cta", "dark": True, "tag": "ALLONS-Y",
         "eyebrow": "PAR OÙ COMMENCER", "eyebrow_kind": "line",
         "title": "On en <em>parle ?</em>",
         "lead": "Trois portes d'entrée, selon votre maturité.",
         "cta": [
             ("→ 01", "Cadrer votre cas d'usage prioritaire."),
             ("→ 02", "Concevoir un premier agent fiable."),
             ("→ 03", "Former vos équipes aux bons réflexes."),
         ]},

        {"type": "closing", "dark": False, "tag": "FIN",
         "title": "Du test au <em>système.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)  # keep_html=True : évite l'erreur os.remove sur dossier monté

"""
2026-06-02_economiser-ses-tokens.py

Carrousel éditorial ReForm — « Économiser ses tokens ».
Comment réduire la consommation de tokens (et le coût des outils IA) en
entreprise, du conseil le plus simple au plus technique.

Archive : régénère le PDF à l'identique avec
    python3 2026-06-02_economiser-ses-tokens.py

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
    "total": 11,
    "theme_meta": "N° 04 — COÛT DES OUTILS IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "2026-06-02_economiser-ses-tokens.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "RÉDUIRE LA FACTURE IA",
         "title": "Économiser<br>ses <em>tokens.</em>",
         "lead": "Chaque échange avec une IA se paie en tokens. "
                 "Voici, du plus simple au plus technique, comment en "
                 "consommer <strong>le moins possible.</strong>",
         "count": "→ 11 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Le token le moins cher,<br>c'est celui qu'on <em>n'envoie pas.</em>",
         "lead": "Avant d'optimiser les prompts, on optimise <strong>l'habitude</strong>. "
                 "La plupart des économies se jouent <strong>avant</strong> d'ouvrir un chat."},

        {"type": "statement", "dark": False, "tag": "01 · STRUCTURER",
         "eyebrow": "NE PAS LANCER L'IA POUR TOUT", "eyebrow_kind": "line",
         "title": "On structure<br><em>avant</em> de prompter.",
         "lead": "Sortir du réflexe « je demande à l'IA d'abord ». Poser son "
                 "propos sur papier ou dans ses notes coûte zéro token — "
                 "et on <strong>prompte mieux</strong> ensuite.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "02 · AGENTISER",
         "eyebrow": "NE PAS TOUT RECOMMENCER", "eyebrow_kind": "line",
         "title": "On agentise avec<br>un <em>contexte précis.</em>",
         "lead": "On arrête le chat sans fin. Un agent (ou Cowork dans Claude) "
                 "bien nourri, c'est <strong>moins d'échanges</strong>, moins de tokens — "
                 "et un contexte réutilisable pour la fois d'après.",
         "lead_italic": True},

        {"type": "statement", "dark": False, "tag": "03 · LE BON MODÈLE",
         "eyebrow": "PAS DE FERRARI POUR LE PAIN", "eyebrow_kind": "line",
         "title": "On choisit le<br><em>bon modèle.</em>",
         "lead": "Inutile de sortir le modèle le plus lourd pour une tâche "
                 "simple. Pour aller chercher le pain au bout de la rue, "
                 "<strong>les jambes suffisent.</strong>",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "04 · ABONNEMENT / CRÉDITS",
         "eyebrow": "TROUVER L'ÉQUILIBRE", "eyebrow_kind": "line",
         "title": "On dose abonnement<br>et <em>crédits.</em>",
         "lead": "Consommer d'abord son abonnement peu coûteux — l'IA Notion, "
                 "par exemple — pour <strong>créer son contexte et tout préparer</strong>, "
                 "avant de passer sur Claude ou un modèle facturé au crédit.",
         "lead_italic": True},

        {"type": "statement", "dark": False, "tag": "05 · SURVEILLER",
         "eyebrow": "GARDER UN ŒIL SUR LA CONSO", "eyebrow_kind": "line",
         "title": "On surveille agents<br>et <em>automatisations.</em>",
         "lead": "Un agent ou un workflow qui s'emballe coûte cher en silence. "
                 "Un <strong>tableau de bord avec alertes</strong> vous fera gagner "
                 "beaucoup d'argent.",
         "lead_italic": True},

        {"type": "list", "dark": True, "tag": "DÉTAIL · OUTILLAGE",
         "eyebrow": "DEUX OUTILS QUI PAYENT VITE",
         "title": "Quand on passe au <em>technique.</em>",
         "items": [
             ("i.",  "Le plugin Caveman",  "sur Claude : jusqu'à 75 % de consommation en moins. Rien à dire de plus."),
             ("ii.", "rtk-ai",             "en CLI : même logique, économies assurées sur chaque session."),
         ]},

        {"type": "statement", "dark": False, "tag": "EN RÉSUMÉ",
         "eyebrow": "DU SIMPLE AU TECHNIQUE", "eyebrow_kind": "dash",
         "title": "Moins de tokens,<br>plus de <em>temps.</em>",
         "lead": "Structurer, agentiser, bien choisir, doser, surveiller, outiller. "
                 "Ces gestes simples vous assurent des économies <strong>d'argent "
                 "et de temps.</strong>",
         "lead_italic": True},

        {"type": "cta", "dark": True, "tag": "FIN",
         "eyebrow": "ON EN PARLE ?",
         "title": "Et votre <em>facture IA ?</em>",
         "lead": "Des questions sur le coût des outils IA pour votre structure ?",
         "cta": [
             ("→", "Envoyez-moi un message."),
         ]},

        {"type": "closing", "dark": False, "tag": "FIN",
         "title": "Et n'oubliez pas :<br>se former, c'est <em>économiser.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)  # keep_html=True : évite l'erreur os.remove sur dossier monté

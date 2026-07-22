"""
2026-06-03_stack-2026.py

Carrousel éditorial ReForm — « Stack 2026 ».
Bilan d'outils IA après 2 ans et plus de pratique pro : ce qui s'est imposé,
côté ReForm comme côté clients. Plus de 50 outils testés, réduits à 5.

Archive : régénère le PDF à l'identique avec
    python3 2026-06-03_stack-2026.py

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
    "total": 10,
    "theme_meta": "N° 05 — STACK & OUTILS IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "2026-06-03_stack-2026.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "DEUX ANS DE PRATIQUE — LE BILAN",
         "title": "Stack <em>2026.</em>",
         "lead": "Quels outils IA se sont vraiment imposés après deux ans "
                 "et plus de pratique <strong>en production</strong> ? "
                 "Côté ReForm comme côté clients.",
         "count": "→ 10 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Plus de cinquante outils<br>testés <em>en production.</em>",
         "lead": "ChatGPT, Claude, Perplexity, Gemini, n8n, Make, Gamma, "
                 "Mistral, Notion, Obsidian… Le marché entier, "
                 "<strong>passé au banc d'essai.</strong>"},

        {"type": "statement", "dark": False, "tag": "LE VERDICT",
         "eyebrow": "APRÈS LE TRI", "eyebrow_kind": "line",
         "title": "Cinquante outils,<br>ramenés à <em>cinq.</em>",
         "lead": "Tous mes champs d'intervention — formations, agents, "
                 "automatisations, communication, R&D — tiennent désormais "
                 "sur <strong>cinq outils.</strong>",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · LA STACK REFORM",
         "eyebrow": "CE AVEC QUOI JE TRAVAILLE",
         "title": "La stack <em>ReForm.</em>",
         "rows": [
             ("01", "le cœur",       "Claude",   "", "Design, Code, Co-work, API — il a remplacé une dizaine d'outils. Mon n° 1."),
             ("02", "la mémoire",    "Notion",   "", "bases projets, KPIs, ROI — mon véritable second cerveau."),
             ("03", "les RAG",       "Obsidian", "", "réservé à mes bases de connaissance documentaires."),
             ("04", "les workflows", "n8n",      "", "self-hosted, le moteur de toutes mes automatisations."),
             ("05", "le visuel",     "ComfyUI",  "", "production image & vidéo, en local."),
         ]},

        {"type": "statement", "dark": False, "tag": "LE FIL ROUGE",
         "eyebrow": "SOUVERAINETÉ × USABILITÉ", "eyebrow_kind": "line",
         "title": "Peu de comptes payants,<br>beaucoup d'<em>open source.</em>",
         "lead": "Deux abonnements seulement — <strong>Claude</strong> et "
                 "<strong>Notion</strong>. Le reste en open source : Obsidian, "
                 "n8n, ComfyUI. Un équilibre qui tient.",
         "lead_italic": True},

        {"type": "list", "dark": True, "tag": "DÉTAIL · CÔTÉ CLIENTS",
         "eyebrow": "CE QUE JE TROUVE EN ARRIVANT",
         "title": "Côté clients, un paysage <em>hétéroclite.</em>",
         "items": [
             ("i.",   "ChatGPT domine",   "mais en simple chat, le plus souvent."),
             ("ii.",  "Google & Microsoft","par habitude — Gmail, Drive, Office."),
             ("iii.", "Ni agent ni auto", "personne n'automatise — normal, ils m'appellent pour ça."),
             ("iv.",  "Formations prompt", "l'apprentissage du prompt domine encore très largement."),
         ]},

        {"type": "statement", "dark": False, "tag": "LA BASCULE",
         "eyebrow": "LÀ OÙ JE LES EMMÈNE", "eyebrow_kind": "line",
         "title": "Du <em>chat</em> vers l'agent<br>et l'<em>automatisation.</em>",
         "lead": "Je ne change rien aux habitudes. J'intègre Microsoft et "
                 "Google à n8n, en API. L'audit de démarrage révèle les "
                 "<strong>répétitions et le temps perdu</strong> — souvent réglés par l'IA.",
         "lead_italic": True},

        {"type": "statement", "dark": True, "tag": "EN RÉSUMÉ",
         "eyebrow": "L'ÉQUILIBRE TROUVÉ", "eyebrow_kind": "dash",
         "title": "Moins d'outils,<br>plus de <em>production.</em>",
         "lead": "Les agents ont remplacé les prompts répétitifs ; les coûts "
                 "se sont stabilisés. Seul <strong>NotebookLM</strong> persiste "
                 "encore — pour combien de temps ?",
         "lead_italic": True},

        {"type": "cta", "dark": False, "tag": "À VOUS",
         "eyebrow": "ET VOUS ?",
         "title": "Elle ressemble à quoi,<br>votre <em>caisse à outils ?</em>",
         "lead": "Dites-moi en commentaire — je suis curieux de voir si on "
                 "converge, ou pas.",
         "cta": [
             ("01", "Commentez votre stack IA du moment."),
             ("02", "Prochaine série : « Pourquoi je quitte… »"),
             ("03", "Premier épisode : NotebookLM → Claude."),
         ]},

        {"type": "closing", "dark": True, "tag": "FIN",
         "title": "On <em>converge ?</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)  # keep_html=True : évite l'erreur os.remove sur dossier monté

"""
exemple_vieilles_casseroles.py

EXEMPLE de carrousel éditorial ReForm, prêt à l'emploi.
Pour un NOUVEAU post : copie ce fichier, renomme-le, adapte le contenu
du dict DECK ci-dessous (sans changer la structure), puis lance :

    python3 exemple_vieilles_casseroles.py

Le PDF est généré à côté du script. Le moteur (carrousel_engine.py) gère
toute la mise en forme : tu ne t'occupes QUE du contenu.

Types de slides disponibles (champ "type") :
  - "cover"     : couverture (eyebrow + grand titre + sous-titre + "→ N SLIDES")
  - "quote"     : slide-citation (gros guillemet + titre + texte)
  - "statement" : slide-affirmation (eyebrow + titre + lead)
  - "rows"      : rangées étiquetées (label mono + nom + description) — ex. les formats
  - "list"      : liste à chiffres romains (i. ii. iii.) — ex. les qualités
  - "cta"       : titre + lead + liste d'appels à l'action (→ 01 / 02 / 03)
  - "closing"   : clôture minimale (un seul titre centré)

Conventions de contenu :
  - Mots-clés en italique : entoure-les de <em>…</em> (Fraunces italic).
  - Emphase forte : <strong>…</strong> (gras).
  - Retour à la ligne dans un titre : <br>.
  - "dark": True => slide sur fond noir ; alterne clair / sombre pour le rythme.
  - "tag" : libellé court repris en haut-droite et en bas-droite (mono).
"""

from carrousel_engine import render

DECK = {
    "total": 8,
    "theme_meta": "N° 02 — AUTOMATISATION IA",   # méta couverture (haut-droite)
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "carrousel_vieilles_casseroles.pdf",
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
    render(DECK)

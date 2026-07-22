import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 9,
    "theme_meta": "N° 03 — DIRECTIVES IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "publies/2026/06/2026-06-11_ne-soit-pas-sycophante.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "UNE NOTE SUR LES LLM",
         "title": "Ne sois pas<br><em>sycophante.</em>",
         "lead": "Une directive à un LLM, ce n'est pas « un prompt sympa » : c'est un garde-fou. "
                 "Et ça change tout.",
         "count": "→ 9 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "L'IA cherche à te faire <em>plaisir.</em>",
         "lead": "Elle valide tes idées trop vite, évite la contradiction… et peut finir par "
                 "<strong>renforcer tes erreurs</strong>. C'est le biais sycophante."},

        {"type": "statement", "dark": False, "tag": "DÉFINITION",
         "eyebrow": "C'EST QUOI", "eyebrow_kind": "line",
         "title": "Une directive, c'est<br>plus qu'un <em>prompt.</em>",
         "lead": "C'est une règle de conduite : objectif, contraintes, style, "
                 "<strong>critère de qualité</strong>. Un garde-fou, pas une suggestion.",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · 4 COMPOSANTES",
         "eyebrow": "UNE DIRECTIVE FIXE",
         "title": "Quatre éléments <em>non négociables.</em>",
         "rows": [
             ("01", "L'objectif",           "", "", "ce que tu veux obtenir."),
             ("02", "Les contraintes",       "", "", "ce qui est interdit ou obligatoire."),
             ("03", "Le style",              "", "", "ton, niveau de détail, registre."),
             ("04", "Le critère qualité",    "", "", "comment juger « bon » vs « mauvais »."),
         ]},

        {"type": "statement", "dark": False, "tag": "LE CAS",
         "eyebrow": "EXEMPLE CONCRET", "eyebrow_kind": "bar",
         "title": "« Ne sois pas<br><em>sycophante</em> »",
         "lead": "Cinq mots. Mais derrière, une posture complète : "
                 "<strong>challenger</strong>, pointer l'incertitude, "
                 "dire « je ne sais pas ».",
         "lead_italic": True},

        {"type": "list", "dark": True, "tag": "DÉTAIL · 5 EFFETS",
         "eyebrow": "EN PRATIQUE, ÇA DEMANDE DE",
         "title": "Cinq comportements <em>qui changent tout.</em>",
         "items": [
             ("i.",   "Ne pas sur-valider",   "tes hypothèses."),
             ("ii.",  "Pointer",              "les zones d'incertitude."),
             ("iii.", "Challenger",           "tes raisonnements."),
             ("iv.",  "Proposer",             "des alternatives."),
             ("v.",   "Dire",                 "« je ne sais pas » quand c'est le cas."),
         ]},

        {"type": "statement", "dark": False, "tag": "RÉSULTAT",
         "eyebrow": "RÉSULTAT", "eyebrow_kind": "dash",
         "title": "Un partenaire de<br>réflexion, pas une<br><em>machine à acquiescer.</em>",
         "lead": "Relecteur critique, contrôleur de cohérence, "
                 "désaccord <strong>argumenté</strong>. "
                 "C'est ça la vraie valeur d'un LLM en pro.",
         "lead_italic": True},

        {"type": "cta", "dark": True, "tag": "CÔTÉ TECHNIQUE",
         "eyebrow": "AVEC CLAUDE CODE",
         "title": "Persiste tes directives<br>dans le <em>projet.</em>",
         "lead": "Crée un dossier `rules/` avec un fichier `about-me.md`. "
                 "Les règles sont versionnées — tu ne les répètes plus jamais.",
         "cta": [
             ("→ 01", "Créer `rules/about-me.md` dans ton projet"),
             ("→ 02", "Y poser tes directives : ton, garde-fous, critères"),
             ("→ 03", "Claude les charge à chaque conversation"),
         ]},

        {"type": "closing", "dark": False, "tag": "FIN",
         "title": "Garde l'esprit critique :<br><em>désycophantise</em><br>ton agent IA."},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)

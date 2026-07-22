import os, sys
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from carrousel_engine import render

DECK = {
    "total": 9,
    "theme_meta": "N° — STACK IA",
    "year": "REFORM · 2026",
    "footer_left": "REFORM · STRATÉGIE IA",
    "out": "publies/2026/06/2026-06-24_anythingllm-pourquoi-ca-mintresse.pdf",
    "slides": [

        {"type": "cover", "dark": False, "tag": "INTRO",
         "eyebrow": "UNE NOTE SUR ANYTHINGLLM",
         "title": "L'IA que vous<br>pouvez vraiment <em>contrôler.</em>",
         "lead": "Trois raisons concrètes d'intégrer AnythingLLM à votre stack "
                 "— pédagogie, confidentialité, connectivité.",
         "count": "→ 9 SLIDES"},

        {"type": "quote", "dark": True, "tag": "INTRO",
         "title": "Claude est une boîte noire côté infra.<br>"
                  "AnythingLLM vous laisse <em>regarder dedans.</em>",
         "lead": "Et quand on forme des gens aux concepts du RAG, "
                 "cette différence change tout."},

        {"type": "statement", "dark": False, "tag": "ANGLE 01",
         "eyebrow": "PÉDAGOGIE", "eyebrow_kind": "line",
         "title": "Rendre <em>visibles</em><br>les concepts invisibles.",
         "lead": "RAG, embeddings, vector store, agents — AnythingLLM les rend "
                 "manipulables sans une ligne de code. Idéal pour les formations.",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · LES CONCEPTS",
         "eyebrow": "CE QU'ON PEUT MONTRER",
         "title": "Des abstractions enfin<br><em>tangibles.</em>",
         "rows": [
             ("CONCEPT 01", "", "RAG",          "", "construire sa base de connaissances privée, étape par étape."),
             ("CONCEPT 02", "", "Embeddings",   "", "voir comment un texte devient un vecteur — et pourquoi ça change tout."),
             ("CONCEPT 03", "", "Vector Store", "", "comprendre où vivent les documents et comment l'IA les retrouve."),
             ("CONCEPT 04", "", "Agents",       "", "orchestrer des tâches complexes sans toucher au code."),
         ]},

        {"type": "statement", "dark": False, "tag": "ANGLE 02",
         "eyebrow": "CONFIDENTIALITÉ", "eyebrow_kind": "line",
         "title": "Vos clients refusent<br>le <em>cloud public.</em>",
         "lead": "Juridique, RH, médical, secteurs régulés : leurs documents "
                 "sensibles ne passent pas la DSI. C'est légitime.",
         "lead_italic": True},

        {"type": "list", "dark": True, "tag": "DÉTAIL · ON-PREMISE",
         "eyebrow": "LA RÉPONSE",
         "title": "RAG 100 % <em>on-premise,</em><br>sans compromis.",
         "items": [
             ("i.",   "Docker self-hosted",  "AnythingLLM tourne en local, dans l'infra du client."),
             ("ii.",  "Ollama",              "le modèle reste sur site — aucune donnée ne sort."),
             ("iii.", "Argument commercial", "concret pour les clients où Claude ne passe pas la DSI."),
         ]},

        {"type": "statement", "dark": False, "tag": "ANGLE 03",
         "eyebrow": "CONNECTIVITÉ", "eyebrow_kind": "line",
         "title": "Une mémoire documentaire<br>branchée sur <em>votre stack.</em>",
         "lead": "API REST, serveur MCP, widget embarqué — AnythingLLM s'intègre "
                 "là où vous travaillez déjà.",
         "lead_italic": True},

        {"type": "rows", "dark": True, "tag": "DÉTAIL · CONNEXIONS",
         "eyebrow": "TROIS BRANCHEMENTS",
         "title": "AnythingLLM au cœur<br>de <em>votre workflow.</em>",
         "rows": [
             ("CONNEXION 01", "", "API REST → n8n",       "", "workflows automatisés avec mémoire documentaire persistante."),
             ("CONNEXION 02", "", "MCP → Claude Desktop", "", "Claude accède aux bases client comme un outil natif."),
             ("CONNEXION 03", "", "Widget → WordPress",   "", "chatbot client embarqué directement sur votre site."),
         ]},

        {"type": "closing", "dark": False, "tag": "FIN",
         "title": "Votre IA,<br><em>vraiment.</em>"},
    ],
}

if __name__ == "__main__":
    render(DECK, keep_html=True)

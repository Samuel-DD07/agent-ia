import sys
from dotenv import load_dotenv

load_dotenv()

# Questions de démonstration du TP
QUESTIONS_DEMO = [
    "Quelles sont les informations du client Marie Dupont ?",
    "Donne-moi le cours actuel d'Apple (AAPL) et du Bitcoin (BTC).",
    "Quel est le prix TTC de l'Ordinateur portable Pro (P001) avec TVA à 20% ?",
    "Combien vaut 500 euros en dollars américains ?",
    "Si j'investis 5000€ à 7% pendant 10 ans, quel capital ?",
]

# Scénario pour tester la mémoire conversationnelle (C2)
DEMO_MEMOIRE = [
    "Donne-moi les infos du client Sophie Bernard.",
    "Quel produit de la catégorie Informatique lui recommandes-tu ?",
    "Calcule le prix TTC de ce produit et dis-moi si elle peut se le permettre.",
]

if __name__ == "__main__":
    from agent import creer_agent, interroger_agent

    args = sys.argv[1:]
    agent = creer_agent()

    if "--demo-memoire" in args:
        # Test de la mémoire : 3 questions liées
        print("--- Démo mémoire conversationnelle ---")
        for i, q in enumerate(DEMO_MEMOIRE, 1):
            print(f"\n[Tour {i}]")
            interroger_agent(agent, q)

    elif "--demo" in args:
        # Lance les 5 questions de démonstration du TP
        for q in QUESTIONS_DEMO:
            interroger_agent(agent, q)

    else:
        # Mode interactif : l'utilisateur pose ses propres questions
        print("\nAgent prêt. Tapez 'quitter' pour arrêter.\n")
        while True:
            try:
                q = input("Question : ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not q or q.lower() in ("quitter", "exit", "quit"):
                break
            interroger_agent(agent, q)

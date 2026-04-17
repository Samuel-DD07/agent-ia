import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.database import rechercher_client, rechercher_produit
from tools.finance import obtenir_cours_action
from tools.portefeuille import calculer_portefeuille

def test_a1_db():
    print("[TEST A1] Vérification de la base de données...")
    res_client = rechercher_client("C001")
    assert "Marie Dupont" in res_client, "Le client C001 est introuvable."
    res_produit = rechercher_produit("P001")
    assert "TTC" in res_produit, "Le produit P001 n'est pas formaté correctement."
    print("Test A1 OK.")

def test_a2_finance():
    print("[TEST A2] Vérification de yfinance...")
    res = obtenir_cours_action("AAPL")
    assert "Erreur" not in res, "Erreur lors de la récupération des données de marché."
    print("Test A2 OK.")

def test_b1_portefeuille():
    print("[TEST B1] Vérification du portefeuille...")
    res = calculer_portefeuille("AAPL:2|MSFT:1")
    assert "Valeur totale" in res, "Le calcul du portefeuille a échoué."
    print("Test B1 OK.")

if __name__ == "__main__":
    print("--- LANCEMENT DES TESTS ---")
    try:
        test_a1_db()
        test_a2_finance()
        test_b1_portefeuille()
        print("\nTous les tests ont réussi.")
    except AssertionError as e:
        print(f"\nÉchec du test : {e}")

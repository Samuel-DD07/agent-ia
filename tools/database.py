import sqlite3
import os
# Chemin vers la base de données SQLite
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database.db")


def rechercher_client(query):
    query = query.strip()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT nom, solde_compte, type_compte FROM clients WHERE id = ? OR nom LIKE ? COLLATE NOCASE",
        (query.upper(), f"%{query}%")
    )
    client = cursor.fetchone()
    conn.close()
    if client:
        return f"Client : {client[0]} | Solde : {client[1]:.2f} € | Type : {client[2]}"
    return f"Aucun client trouvé pour : '{query}'"


def rechercher_produit(query):
    query = query.strip()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT nom, prix_ht, stock FROM produits WHERE id = ? OR nom LIKE ? COLLATE NOCASE",
        (query.upper(), f"%{query}%")
    )
    produit = cursor.fetchone()
    conn.close()
    if produit:
        tva = produit[1] * 0.20
        ttc = produit[1] + tva
        return (f"Produit : {produit[0]} | HT : {produit[1]:.2f} € "
                f"| TVA : {tva:.2f} € | TTC : {ttc:.2f} € | Stock : {produit[2]}")
    return f"Aucun produit trouvé pour : '{query}'"


def lister_tous_les_clients(query=""):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, type_compte, solde_compte FROM clients")
    clients = cursor.fetchall()
    conn.close()
    result = "Liste des clients :\n"
    for c in clients:
        result += f"  {c[0]} : {c[1]} | {c[2]} | Solde : {c[3]:.2f} €\n"
    return result

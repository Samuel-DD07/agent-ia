import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

# Données initiales des clients
CLIENTS = [
    ("C001", "Marie Dupont",   "marie.dupont@email.fr", "Paris", 15420.50, "Premium", "2021-03-15", 8750.00),
    ("C002", "Jean Martin",    None, None, 3200.00,  "Standard", None, 0.0),
    ("C003", "Sophie Bernard", None, None, 28900.00, "VIP",      None, 0.0),
    ("C004", "Lucas Petit",    None, None, 750.00,   "Standard", None, 0.0),
]

# Données initiales des produits
PRODUITS = [
    ("P001", "Ordinateur portable Pro", 899.00, 45),
    ("P002", "Souris ergonomique",       49.90, 120),
    ("P003", "Bureau réglable",         350.00,  18),
    ("P004", "Casque audio sans fil",   129.00,  67),
    ("P005", "Écran 27 pouces 4K",      549.00,  30),
]


def init_db():
    print(f"Initialisation de la base : {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # On recrée proprement les tables à chaque fois
    cursor.execute("DROP TABLE IF EXISTS clients")
    cursor.execute("DROP TABLE IF EXISTS produits")

    cursor.execute("""
    CREATE TABLE clients (
        id TEXT PRIMARY KEY,
        nom TEXT NOT NULL,
        email TEXT,
        ville TEXT,
        solde_compte REAL DEFAULT 0.0,
        type_compte TEXT,
        date_inscription TEXT,
        achats_total REAL DEFAULT 0.0
    )
    """)

    cursor.execute("""
    CREATE TABLE produits (
        id TEXT PRIMARY KEY,
        nom TEXT NOT NULL,
        prix_ht REAL NOT NULL,
        stock INTEGER DEFAULT 0
    )
    """)

    cursor.executemany(
        "INSERT INTO clients VALUES (?,?,?,?,?,?,?,?)", CLIENTS
    )
    cursor.executemany(
        "INSERT INTO produits VALUES (?,?,?,?)", PRODUITS
    )

    conn.commit()
    conn.close()
    print("Base de données prête !")


if __name__ == "__main__":
    init_db()

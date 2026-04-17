# Agent Financier — Projet TP

Agent conversationnel LangChain avec outils financiers, interface web et API REST.

## Lancer avec Docker

```bash
cp .env.example .env   # puis remplir les clés
docker compose up --build
```

- Interface web : http://localhost:8501  
- API REST (docs) : http://localhost:8000/docs

## Lancer en local

```bash
pip install -r requirements.txt
python init_db.py       # crée la base SQLite
streamlit run app.py    # interface web
uvicorn api:app --reload  # API REST
python main.py          # CLI interactif
```

## Variables d'environnement (.env)

```
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...   # optionnel, pour la recherche web
```

## Fonctionnalités

| Partie | Description |
|--------|-------------|
| A1 | Base de données SQLite (clients, produits) |
| A2 | Cours boursiers réels avec yfinance |
| A3 | Recherche web avec TavilySearch |
| B1 | Calcul de portefeuille boursier |
| B2 | Exécution de code Python (PythonREPL) |
| C1 | Interface Streamlit |
| C2 | Mémoire conversationnelle |
| D1 | API REST FastAPI |

## Tests rapides (pour le correcteur)

Exemples de requêtes :

- **A1 (DB SQLite)** : "Donne moi les infos du client C001"
- **A2 (yfinance)** : "Donne le cours de AAPL"
- **A3 (Tavily)** : "Quelles sont les pires actus d'Apple aujourd'hui ?"
- **B1 (Portefeuille)** : "Donne la valeur du portefeuille: AAPL:10|MSFT:5"
- **B2 (PythonREPL)** : "Calcule moi la racine carrée de 245 modulo 3 via python"
- **C1 & C2 (Streamlit & Mémoire)** : Sur l'app web posez :
  1. "Infos sur Sophie Bernard svp"
  2. "Qu'est-ce que tu lui recommandes ?"
  3. "Elle peut se le payer avec son solde ?"
- **D1 (API)** : Allez sur `http://localhost:8000/docs`, testez l'endpoint avec `{ "query": "cours de LVMH" }`

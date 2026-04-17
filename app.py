import streamlit as st
from agent import creer_agent

st.set_page_config(page_title="Agent Financier", layout="wide")

if "agent" not in st.session_state:
    st.session_state.agent = creer_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("Outils disponibles")
    st.markdown("""
- Recherche client / produit (SQLite)
- Cours boursiers réels (yfinance)
- Calcul de portefeuille (yfinance)
- Calculs financiers (TVA, marges, prêts)
- Conversion devises (API Frankfurter)
- Résumé / mots-clés texte
- Recommandation produits
- Recherche web (Tavily)
- Exécution Python (REPL)
    """)
    if st.button("Réinitialiser"):
        st.session_state.messages = []
        st.session_state.agent = creer_agent()
        st.rerun()

st.title("Assistant Financier")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
question = st.chat_input("Posez votre question...")
if question:
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("assistant"):
        with st.spinner("Chargement..."):
            try:
                result = st.session_state.agent.invoke({"input": question})
                reponse = result["output"]
            except Exception as e:
                reponse = f"Erreur : {e}"
        st.markdown(reponse)

    st.session_state.messages.append({"role": "assistant", "content": reponse})

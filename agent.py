import os
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic import hub
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_experimental.tools import PythonREPLTool

from tools.database import rechercher_client, rechercher_produit, lister_tous_les_clients
from tools.finance import obtenir_cours_action, obtenir_cours_crypto
from tools.calculs import calculer_tva, calculer_interets_composes, calculer_marge, calculer_mensualite_pret
from tools.api_publique import convertir_devise, obtenir_taux_du_jour
from tools.texte import resumer_texte, formater_rapport, extraire_mots_cles
from tools.recommandation import recommander_produits
from tools.portefeuille import calculer_portefeuille

repl = PythonREPLTool()
repl.description = (
    "Exécute du code Python pour des calculs complexes. "
    "Entrée : code Python valide sous forme de chaîne."
)

tools = [
    Tool(name="rechercher_client", func=rechercher_client,
         description="Recherche un client par nom ou ID (ex: C001). Retourne solde et type de compte."),
    Tool(name="rechercher_produit", func=rechercher_produit,
         description="Recherche un produit par nom ou ID. Retourne prix HT, TVA, TTC, stock."),
    Tool(name="lister_clients", func=lister_tous_les_clients,
         description="Liste tous les clients."),

    Tool(name="cours_action", func=obtenir_cours_action,
         description="Cours boursier d'une action. Entrée : symbole ex AAPL, MSFT, TSLA."),
    Tool(name="cours_crypto", func=obtenir_cours_crypto,
         description="Cours d'une crypto. Entrée : symbole ex BTC, ETH, SOL."),

    Tool(name="calculer_portefeuille", func=calculer_portefeuille,
         description="Valeur totale d'un portefeuille. Entrée : SYMBOLE:QUANTITE|... ex AAPL:10|MSFT:5"),

    Tool(name="calculer_tva", func=calculer_tva,
         description="Calcule TVA et TTC. Entrée : prix_ht,taux ex 100,20"),
    Tool(name="calculer_interets", func=calculer_interets_composes,
         description="Intérêts composés. Entrée : capital,taux,années ex 10000,5,3"),
    Tool(name="calculer_marge", func=calculer_marge,
         description="Marge commerciale. Entrée : prix_vente,cout_achat ex 150,80"),
    Tool(name="calculer_mensualite", func=calculer_mensualite_pret,
         description="Mensualité prêt. Entrée : capital,taux,mois ex 200000,3.5,240"),

    Tool(name="convertir_devise", func=convertir_devise,
         description="Conversion devises. Entrée : montant,FROM,TO ex 100,USD,EUR"),
    Tool(name="taux_du_jour", func=obtenir_taux_du_jour,
         description="Taux du jour pour une devise. Entrée : code devise ex EUR"),

    Tool(name="resumer_texte", func=resumer_texte,
         description="Résume un texte. Entrée : texte complet."),
    Tool(name="formater_rapport", func=formater_rapport,
         description="Formate en rapport. Entrée : Cle1:Val1|Cle2:Val2"),
    Tool(name="extraire_mots_cles", func=extraire_mots_cles,
         description="Extrait les mots-clés d'un texte. Entrée : texte complet."),

    Tool(name="recommander_produits", func=recommander_produits,
         description="Recommande des produits. Entrée : budget,categorie,type_compte ex 300,Informatique,Premium"),

    TavilySearchResults(max_results=3),

    repl,
]


def creer_agent():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0,
                     openai_api_key=os.getenv("OPENAI_API_KEY"))

    prompt = hub.pull("hwchase17/openai-tools-agent")

    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    agent = create_openai_tools_agent(llm=llm, tools=tools, prompt=prompt)

    return AgentExecutor(agent=agent, tools=tools, verbose=True,
                         max_iterations=10, memory=memory,
                         handle_parsing_errors=True)


def interroger_agent(agent, question):
    print(f"\n{'='*60}")
    print(f"Question : {question}")
    print("=" * 60)
    result = agent.invoke({"input": question})
    print(f"\nRéponse : {result['output']}")
    return result

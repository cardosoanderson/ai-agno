from dotenv import load_dotenv
from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb

# Acesso a vaariável de ambiente
load_dotenv()

# modelo de llm
MODELO_LLM = "qwen/qwen3.8-27b"

db = SqliteDb(db_file='ai-agno/tmp/data.db')

# Agente config
agent = Agent(
    model= Groq(id=MODELO_LLM),
    tools=[TavilyTools()] # API de busca e acesso à web em tempo real - LLM e RAG
)

agent.print_response('Use suas ferramentas para pesquisar a temperatura de hoje em SP', session_id='sp_session', user_id='Anderson')


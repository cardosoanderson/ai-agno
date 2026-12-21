from dotenv import load_dotenv
from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.tools.yfinance import YFinanceTools
from agno.models.groq import Groq
from datetime import date, timedelta

# Acesso a vaariável de ambiente
load_dotenv()

# modelo de llm
MODELO_LLM = "qwen/qwen3.8-27b"

# Agente config
agent = Agent(
    model= Groq(id=MODELO_LLM),
    tools=[YFinanceTools()], # biblioteca gratuita e de código aberto usada para baixar dados financeiros do Yahoo Finance.
    instructions= 'não use tabelas para mostrar informação final.'
)

agent.print_response(f'Qual a cotação a apple na data {date.today() - timedelta(1)}?', stream=True)


from dotenv import load_dotenv
from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from agno.models.google import Gemini
from datetime import date, timedelta

# Acesso a vaariável de ambiente
load_dotenv()

# modelo de llm - gemini gcp
MODELO_LLM = "gemini-3.5-flash-lite"

# funciton tools
def escala_to_fh(temperature_celsius: float):
    """Converte a temperatura de Celsius para Fahrenheit.
    
    Args:
        temperature_celsius (float): A temperatura em graus Celsius.

    Returns:
        float: A temperatura convertida para Fahrenheit.
    """
    return (temperature_celsius * 9/5)

# Agente config
agent = Agent(
    model= Gemini(id=MODELO_LLM),
    tools=[
        TavilyTools(), # API de busca e acesso à web em tempo real - LLM e RAG
        escala_to_fh,
        ], 
    debug_mode=True,
    instructions= 'quero a resposta direta sem explicação'
)

agent.print_response(f'Use suas ferramentas para pesquisar a temperatura da data {date.today()} em SP em Fahrenheit')


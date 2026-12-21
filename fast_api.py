from dotenv import load_dotenv
from agno.agent import Agent
from agno.os import AgentOS
from agno.tools.tavily import TavilyTools
from agno.models.google import Gemini
from datetime import date, timedelta
from agno.db.sqlite import SqliteDb

# Acesso a vaariável de ambiente
load_dotenv()

# modelo de llm - gemini gcp
MODELO_LLM = "gemini-3.5-flash-lite"

# Agente config
agent = Agent(
    name='Asistente',
    model= Gemini(id=MODELO_LLM),
    instructions= ['Você é um assitente de ajuda de ia'],
    markdown= True,
    db=SqliteDb(db_file="agents.db"),
    add_history_to_context=True,
    num_history_runs=5
)

agent_os = AgentOS(
    id='my-first-os',
    description='my first AgentOS',
    agents=[agent]
)

app = agent_os.get_app()

# test conection
@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == '__main__':
    agent_os.serve(app="fast_api:app", host="0.0.0.0", port=10000, reload=True)


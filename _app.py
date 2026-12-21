from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini
from agno.os import AgentOS

load_dotenv()

# modelo de llm - gemini gcp
MODELO_LLM = "gemini-3.5-flash-lite"

agent = Agent(
    name="Assistente Principal",
    id="assistente-principal",
    model=Gemini(id=MODELO_LLM),
    markdown=True,
)

agent_os = AgentOS(agents=[agent])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="_app:app", host="0.0.0.0", port=7777, reload=True)
from agno.agent import Agent
from agno.models.groq import Groq
from agno.models.message import Message
from dotenv import load_dotenv

load_dotenv()

MODELO_GROQ = "qwen/qwen3.8-27b"

agent = Agent(
    model=Groq(id=MODELO_GROQ),
    markdown=True,
)



agent.print_response("Responda apenas ok.", stream=False)

msg = Message(
    role='user',
    content=[{"type": "text","text":"E aí, me chamo Anderson."}]
)

response = agent.run(input=[msg], stream=False)
print(response.content)
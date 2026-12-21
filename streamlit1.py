import requests
import json
from pprint import pprint
import streamlit as st

AGENT_ID = "asistente"
ENDPOINT = f"http://localhost:7777/agents/{AGENT_ID}/runs"


def get_response_stream(message: str):
    response = requests.post(
        url = ENDPOINT,
        data = {
            "message": message,
            "stream": "true"
        },
        stream = True
    )

    #print("Enviado:", response.request.body)
    #print("Retorno:", response.status_code, response.text)

    for i in response.iter_lines():
        if i:
            if i.startswith(b'data: '):
                data = i[6:] # remove 'data: ' prefix
                try:
                    event = json.loads(data)
                    yield event
                except json.JSONDecodeError:
                    continue

    #return response
def print_streaming_response(message: str):
    for event in get_response_stream(message):
        event_type = event.get("event", "")

        # Inicio de execução
        if event_type == 'RunStarted':
            print("Execução iniciada...")

        # Conteúdo da resposta
        elif event_type == 'RunContent':
            content = event.get("content", "")
            if content:
                print(content, end="", flush=True)

        # Tool call iniciada
        elif event_type == 'ToolCallStarted':
            tool = event.get("tool", {})
            tool_name = tool.get("tool_name", "Unknown")
            tool_args = tool.get("tool_args", {})
            print(f"TOOL INICIADA: {tool_name}")
            print(f"ARGUMENTO: {json.dumps(tool_args, indent=2)}")
            print("-"*50)

        # Tool call concluído
        elif event_type == 'ToolCallCompleted':
            tool_name = event.get("tool", {}).get("tool_name")
            print(f"TOOL CONCLUÍDA: {tool_name}")
            print("-"*50)
            
        # Execução concluída
        elif event_type == 'RunCompleted':
            print("Execução concluída!")
            metrics = event.get("metrics", {})
            if metrics:
                print(f"MÉTRICAS: {json.dumps(metrics, indent=2)}")

if __name__ == "__main__":
    while True:
        message = input("Digite uma mensagem: ")
        print_streaming_response(message)
      #  print(response)
      #  st.write(response.text) # print saida no servidor streamlit
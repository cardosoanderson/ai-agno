import requests
import json
from pprint import pprint
import streamlit as st
import uuid
import os

AGENT_ID = "asistente"
ENDPOINT = f"{os.getenv('FASTAPI_URL')}/agents/{AGENT_ID}/runs"

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

def get_response_stream(message: str):
    response = requests.post(
        url = ENDPOINT,
        data = {
            "message": message,
            "stream": "true",
            "session_id": st.session_state.session_id
        },
        stream = True
    )

    for i in response.iter_lines():
        if i:
            if i.startswith(b'data: '):
                data = i[6:] # remove 'data: ' prefix
                try:
                    event = json.loads(data)
                    yield event
                except json.JSONDecodeError:
                    continue


st.set_page_config(page_title="LLM") # nome na tag da pagina
st.title("Assistente AI") # nome do agente

# histórico
if "messages" not in st.session_state:
    st.session_state.messages = []

# mostra histórico de mensagens da conversa streamlit
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant" and msg.get("process"):
            with st.expander(label="Process", expanded=False):
                st.json(msg["process"])
        st.markdown(msg["content"])


if prompt := st.chat_input("Digite sua mensagem..."):
    # adiciona mensagem do usuario (na memoria do streamlit)
    st.session_state.messages.append({"role":"user", "content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # adiciona respposta do assitente
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""

    # processamento streaming
    for event in get_response_stream(prompt):
        event_type = event.get("event", "")

        # Tool call iniciada
        if event_type == 'ToolCallStarted':
            tool_name = event.get("tool", {}).get("tool_name")

            with st.status(f"executando {tool_name}...", expanded=True):
                st.json(event.get("tool",{}).get("tool_args", {}))

        # Tool call concluído
        elif event_type == 'RunContent':
            content = event.get("content", "")
            if content:
                full_response += content
                response_placeholder.markdown(full_response + " ")
    
    response_placeholder.markdown(full_response)
    # Salvar resposta e histórico na session state
    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":full_response
        }
    )


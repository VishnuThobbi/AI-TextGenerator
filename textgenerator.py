import streamlit as st
from langchain_community.llms.ollama import Ollama

st.title('Text Generator')

if "messages" not in st.session_state:
    st.session_state.messages = []


llm = Ollama(
    model="llama3",
    num_predict=500,
    temperature=0.7
)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


if user_prompt := st.chat_input('Enter your prompt'):
    st.chat_message("user").markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    response = llm.invoke(user_prompt)

    st.chat_message("assistant").markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})


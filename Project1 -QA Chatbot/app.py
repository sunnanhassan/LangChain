import os
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

SYSTEM_PROMPT = (
    "You are a helpful, accurate AI assistant in a multi-turn Q&A chat application. "
    "Use the provided conversation history to resolve pronouns, follow-up questions, "
    "and earlier context naturally. Keep answers clear, concise, and well-structured. "
    "If a follow-up is ambiguous or lacks context even with the chat history, ask a "
    "brief clarifying question instead of guessing."
)

st.set_page_config(page_title="Q&A Chatbot with Memory", page_icon="💬", layout="centered")
st.title("💬 Q&A Chatbot with Conversation Memory")
st.caption("Multi-turn Q&A powered by LangChain & Streamlit")

with st.sidebar:
    st.header("Settings")
    default_model = os.getenv("MODEL_NAME", "openai:gpt-4o-mini")
    model_name = st.text_input("Model", value=default_model, help="Format: provider:model (e.g. openai:gpt-4o-mini or google_genai:gemini-2.5-flash)")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.3, step=0.1)

    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]

# Render existing conversation (skip system message)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# Handle new user input
if user_input := st.chat_input("Ask a question..."):
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        try:
            llm = init_chat_model(model_name, temperature=temperature)
            response = llm.invoke(st.session_state.messages)
            reply = response.content
            st.markdown(reply)
            st.session_state.messages.append(AIMessage(content=reply))
        except Exception as exc:
            st.error(
                f"Failed to get a response from `{model_name}`. "
                f"Check your `.env` API key and model name.\n\nDetails: {exc}"
            )

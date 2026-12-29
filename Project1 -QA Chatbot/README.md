# Project 1: Q&A Chatbot with Conversation Memory

An interactive multi-turn Q&A chatbot built with **Streamlit** and **LangChain** that maintains conversation history across turns.

## Features
- **Environment-based configuration** via `python-dotenv` (`.env`)
- **Provider-agnostic model initialization** using LangChain's `init_chat_model`
- **Session conversation memory** (`SystemMessage`, `HumanMessage`, `AIMessage` stored in `st.session_state.messages`)
- **Streamlit Chat UI** with sidebar controls for model selection, temperature, and clearing history

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file from `.env.example` and add your API key:
   ```bash
   cp .env.example .env
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

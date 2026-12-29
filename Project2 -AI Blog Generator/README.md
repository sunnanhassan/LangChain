# Project 2: AI Blog Generator

A 3-step AI blog generation pipeline built with **Streamlit** and **LangChain**.

## Pipeline Flow
1. **Structured Outline** — Generates a clear outline from the topic, tone, and key components.
2. **Detailed Draft** — Expands the outline into a full draft with practical examples.
3. **Final Polished Blog** — Refines grammar, flow, and readability into publish-ready Markdown.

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

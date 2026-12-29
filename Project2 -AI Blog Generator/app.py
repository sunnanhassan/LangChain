import os
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

BASE_CONTEXT = (
    "Context: You are part of an AI Blog Generator pipeline that works in 3 stages "
    "based on the user's topic, tone, and key components: (1) creating a structured "
    "outline, (2) writing a detailed draft blog, and (3) producing a final polished "
    "blog for grammar, flow, and readability.\n\n"
    "Instruction: Using the given topic, tone, and key components, first create a "
    "clear outline, then write a complete draft based on it, and finally polish it "
    "into a publish-ready Markdown blog. Maintain the requested tone in every step, "
    "include practical examples, and state clear assumptions for any missing details."
)

st.set_page_config(page_title="AI Blog Generator", page_icon="✍️", layout="centered")
st.title("✍️ AI Blog Generator (3-Step Pipeline)")
st.caption("Outline → Draft → Polished Publish-Ready Blog")

with st.sidebar:
    st.header("Settings")
    default_model = os.getenv("MODEL_NAME", "openai:gpt-4o-mini")
    model_name = st.text_input(
        "Model",
        value=default_model,
        help="Format: provider:model (e.g. openai:gpt-4o-mini or google_genai:gemini-2.5-flash)",
    )
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.5, step=0.1)

with st.form("blog_form"):
    topic = st.text_input("Blog Topic", placeholder="e.g., How RAG Improves Enterprise AI Search")
    tone = st.selectbox(
        "Tone",
        ["Professional", "Casual", "Technical", "Storytelling", "Educational", "Persuasive"],
    )
    key_components = st.text_area(
        "Key Components / Points",
        placeholder="e.g.,\n- Why standard LLMs hallucinate\n- Vector embeddings & retrieval\n- Real-world use case\n- Best practices",
        height=130,
    )
    submitted = st.form_submit_button("Generate Blog", use_container_width=True)

if submitted:
    if not topic.strip():
        st.warning("Please enter a blog topic.")
    else:
        try:
            llm = init_chat_model(model_name, temperature=temperature)
            parser = StrOutputParser()

            outline_prompt = ChatPromptTemplate.from_messages([
                ("system", BASE_CONTEXT),
                (
                    "human",
                    "Stage 1 (Structured Outline): Create a clear, structured blog outline.\n"
                    "Topic: {topic}\nTone: {tone}\nKey Components:\n{key_components}",
                ),
            ])

            draft_prompt = ChatPromptTemplate.from_messages([
                ("system", BASE_CONTEXT),
                (
                    "human",
                    "Stage 2 (Detailed Draft): Write a complete, detailed blog draft based on this outline.\n"
                    "Topic: {topic}\nTone: {tone}\nKey Components:\n{key_components}\n\n"
                    "Outline:\n{outline}",
                ),
            ])

            polish_prompt = ChatPromptTemplate.from_messages([
                ("system", BASE_CONTEXT),
                (
                    "human",
                    "Stage 3 (Final Polished Blog): Polish the draft for grammar, flow, and readability. "
                    "Return a publish-ready Markdown blog.\n"
                    "Tone: {tone}\n\nDraft:\n{draft}",
                ),
            ])

            with st.status("Running 3-step blog generation pipeline...", expanded=True) as status:
                st.write("1/3 Generating structured outline...")
                outline = (outline_prompt | llm | parser).invoke({
                    "topic": topic,
                    "tone": tone,
                    "key_components": key_components or "None specified",
                })

                st.write("2/3 Writing detailed draft...")
                draft = (draft_prompt | llm | parser).invoke({
                    "topic": topic,
                    "tone": tone,
                    "key_components": key_components or "None specified",
                    "outline": outline,
                })

                st.write("3/3 Polishing final blog...")
                final_blog = (polish_prompt | llm | parser).invoke({
                    "tone": tone,
                    "draft": draft,
                })
                status.update(label="Blog generated!", state="complete", expanded=False)

            with st.expander("Stage 1: Structured Outline", expanded=False):
                st.markdown(outline)

            with st.expander("Stage 2: Detailed Draft", expanded=False):
                st.markdown(draft)

            st.subheader("Stage 3: Final Polished Blog")
            st.markdown(final_blog)

            with st.expander("Copy / Export Markdown", expanded=False):
                st.code(final_blog, language="markdown")
                st.download_button(
                    label="Download Blog (.md)",
                    data=final_blog,
                    file_name="blog_post.md",
                    mime="text/markdown",
                )

        except Exception as exc:
            st.error(
                f"Failed to generate blog with `{model_name}`. "
                f"Check your `.env` API key and model name.\n\nDetails: {exc}"
            )

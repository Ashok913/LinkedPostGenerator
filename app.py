import streamlit as st
from llm_helper import llm
from langchain_core.prompts import PromptTemplate

st.set_page_config(page_title="LinkedIn Post Generator")

st.title("🚀 LinkedIn Post Generator (GenAI)")

idea = st.text_area("Enter your idea")

if st.button("Generate LinkedIn Post"):
    template = """
    Write a professional LinkedIn post based on this idea:

    {idea}

    Rules:
    - Friendly professional tone
    - Use emojis
    - Add 3–5 relevant hashtags
    """

    prompt = PromptTemplate(
        template=template,
        input_variables=["idea"]
    )

    chain = prompt | llm
    response = chain.invoke({"idea": idea})

    st.subheader("Generated Post")
    st.write(response.content)

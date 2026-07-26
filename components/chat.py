import streamlit as st

from utils.ai_service import generate_ai_summary


def show_chat(df):
    st.title("Ask AI")

    st.caption(
        "Ask questions about your dataset in natural language."
    )

    st.divider()

    question = st.text_input(
        "Enter your question"
    )

    if st.button(
        "Ask AI",
        use_container_width=True
    ):

        if question.strip() == "":

            st.warning("Please enter a question.")

            return

        sample = df.head(15).to_markdown(index=False)

        prompt = f"""
You are a Business Intelligence Assistant.

Dataset Columns:

{list(df.columns)}

Sample Data:

{sample}

User Question:

{question}

Answer only using the dataset provided.

If the answer cannot be determined from the data,
say so honestly.

Keep your response concise.
"""

        try:

            with st.spinner("💬 Thinking..."):
                answer = generate_ai_summary(prompt)

            st.success("✅ Answer Ready!")

            with st.container(border=True):
                st.markdown(answer)

        except Exception as e:
            st.error(f"AI Error: {e}")
import streamlit as st

from utils.dataset_analyzer import build_prompt
from utils.ai_service import generate_ai_summary
from utils.alerts import generate_alerts


def show_ai_summary(df, summary):
    """
    Displays AI-generated insights.
    """
    if "ai_summary" not in st.session_state:
        st.session_state.ai_summary = None

    st.title("AI Executive Summary")

    st.caption(
        "Automatically generated business insights powered by AI."
    )

    st.divider()
    alerts = generate_alerts(df)

    if alerts:

        st.subheader("🚨 AI Alerts")

        for alert in alerts:

            st.warning(alert)

    st.divider()

    st.subheader("AI Executive Summary")

    if st.button("Generate AI Insights", use_container_width=True):

        try:

            prompt = build_prompt(df, summary)

            with st.spinner("AI is analyzing your dataset..."):
                response = generate_ai_summary(prompt)

                st.session_state.ai_summary = response

            st.success("✅ Analysis Complete!")


        except Exception as e:
            st.error(f"AI Error: {e}")

    if st.session_state.ai_summary:

        st.markdown("---")

        with st.container(border=True):
            st.markdown(st.session_state.ai_summary)
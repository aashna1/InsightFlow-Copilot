import streamlit as st

from utils.chart_generator import generate_charts


def show_charts(df):
    """
    Displays automatically generated visualizations.
    """
    st.title("Interactive Visualizations")

    st.caption(
        "Explore your dataset through automatically generated charts."
    )

    st.divider()


    charts = generate_charts(df)

    if not charts:
        st.warning("No charts could be generated for this dataset.")
        return

    # Display charts in a 2-column responsive layout
        
    for i in range(0, len(charts), 2):

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.plotly_chart(
                    charts[i],
                    use_container_width=True
                )

        if i + 1 < len(charts):
            with col2:
                with st.container(border=True):
                    st.plotly_chart(
                        charts[i + 1],
                        use_container_width=True
                    )
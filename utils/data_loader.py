import pandas as pd
import streamlit as st

from utils.cleaner import clean_dataset
from utils.dataset_analyzer import get_dataset_summary


@st.cache_data
def load_dataset(uploaded_file):

    df = pd.read_csv(uploaded_file)

    raw_rows = len(df)

    df = clean_dataset(df)

    clean_rows = len(df)

    summary = get_dataset_summary(df)

    return (
        df,
        raw_rows,
        clean_rows,
        summary
    )
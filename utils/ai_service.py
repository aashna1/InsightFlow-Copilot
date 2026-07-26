import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

import streamlit as st

@st.cache_data(show_spinner=False)

def generate_ai_summary(prompt):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    completion = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3

    )

    return completion.choices[0].message.content
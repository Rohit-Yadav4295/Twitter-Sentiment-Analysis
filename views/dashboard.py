import streamlit as st
from controllers.auth_controller import get_user_history
import pandas as pd

def dashboard_page(username):
    st.title("📊 Dashboard - Your History")
    df = get_user_history(username)
    if df.empty:
        st.info("No history yet.")
    else:
        st.dataframe(df)
        st.bar_chart(df['fine_grained_sentiment'].value_counts())

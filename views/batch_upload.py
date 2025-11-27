import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from controllers.sentiment_controller import analyze_batch

def batch_upload_page(username):
    st.title("📂 Batch Upload Analysis")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        text_col = next((c for c in ['text','Tweet','Tweet content'] if c in df.columns), None)
        if not text_col:
            st.error("CSV must contain text column")
            return
        df = analyze_batch(df,text_col,username)
        st.dataframe(df[[text_col,'predicted_sentiment','fine_grained_sentiment']].head())

        st.subheader("Sentiment Distribution")
        fig, ax = plt.subplots()
        sns.countplot(x='fine_grained_sentiment', data=df,
                      order=['Very Negative','Negative','Neutral','Positive','Very Positive'], ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

        csv = df[[text_col,'predicted_sentiment','fine_grained_sentiment']].to_csv(index=False).encode('utf-8')
        st.download_button("Download CSV",csv,"results.csv","text/csv")

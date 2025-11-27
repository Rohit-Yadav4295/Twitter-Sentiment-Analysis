import streamlit as st
from controllers.sentiment_controller import analyze_single_tweet

def single_tweet_page(username):
    st.title("📝 Single Tweet Analysis")
    tweet = st.text_area("Enter Tweet:")
    if st.button("Analyze"):
        if tweet.strip():
            res = analyze_single_tweet(tweet,username)
            st.write("### Model Prediction:", res['model_prediction'])
            st.write("### Fine-Grained Sentiment:", res['fine_grained'])

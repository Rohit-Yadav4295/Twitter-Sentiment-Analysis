import joblib
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from controllers.auth_controller import add_to_history
import pandas as pd

# Load model & vectorizer
model = joblib.load("models/sentiment_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

def fine_grained_sentiment(text):
    score = sia.polarity_scores(text)['compound']
    if score <= -0.6:
        return 'Very Negative'
    elif score <= -0.2:
        return 'Negative'
    elif score < 0.2:
        return 'Neutral'
    elif score < 0.6:
        return 'Positive'
    else:
        return 'Very Positive'

def analyze_single_tweet(text, username=None):
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    fine = fine_grained_sentiment(text)
    if username:
        add_to_history(username,text,pred,fine)
    return {"model_prediction":pred,"fine_grained":fine}

def analyze_batch(df, text_col, username=None):
    preds,fines = [],[]
    for text in df[text_col]:
        res = analyze_single_tweet(text, username)
        preds.append(res['model_prediction'])
        fines.append(res['fine_grained'])
    df['predicted_sentiment'] = preds
    df['fine_grained_sentiment'] = fines
    return df

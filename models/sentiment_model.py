import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('stopwords')
nltk.download('vader_lexicon')

stop = set(stopwords.words('english'))
sia = SentimentIntensityAnalyzer()

# Load ML model & vectorizer
model = joblib.load("models/sentiment_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

def clean_tweet(text):
    text = re.sub(r'http\S+', '', str(text))
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'#', '', text)
    text = re.sub(r'[^A-Za-z\s]', '', text)
    text = text.lower().strip()
    text = ' '.join([word for word in text.split() if word not in stop])
    return text

def predict_sentiment(text):
    clean_text = clean_tweet(text)
    pred = model.predict(vectorizer.transform([clean_text]))[0]
    return pred

def fine_grained_sentiment(text):
    score = sia.polarity_scores(clean_tweet(text))['compound']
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

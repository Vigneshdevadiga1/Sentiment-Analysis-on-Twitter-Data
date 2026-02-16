import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download required NLTK resources (first run only)
nltk.download('vader_lexicon')

# ------------------------------------------------
# LOAD DATASET
# ------------------------------------------------
data = pd.read_csv("twitter_dataset.csv", encoding="latin-1")

# Clean column names
data.columns = data.columns.str.strip().str.lower()

print("Dataset Columns:", data.columns.tolist())

# Identify tweet text column
if 'text' in data.columns:
    data = data[['text']]
else:
    # Assume last column contains tweet text
    data = data.iloc[:, [-1]]
    data.columns = ['text']

# Remove empty rows
data.dropna(inplace=True)

print("Total Tweets Loaded:", len(data))

# ------------------------------------------------
# NLP SENTIMENT ANALYSIS USING VADER
# ------------------------------------------------
sia = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = sia.polarity_scores(str(text))
    compound = score['compound']

    if compound >= 0.05:
        return "Positive"
    elif compound <= -0.05:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
data['sentiment'] = data['text'].apply(get_sentiment)

print("\nSample Predictions:")
print(data[['text', 'sentiment']].head())

# ------------------------------------------------
# USER INPUT TOOL
# ------------------------------------------------
print("\nSentiment Analysis Tool Ready (NLTK - VADER)")

while True:
    tweet = input("\nEnter a tweet (type 'exit' to quit): ")

    if tweet.lower() == "exit":
        print("Program Ended")
        break

    result = get_sentiment(tweet)
    print("Sentiment:", result)
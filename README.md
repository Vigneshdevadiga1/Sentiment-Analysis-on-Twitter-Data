# Sentiment-Analysis-on-Twitter-Data
📊 Sentiment Analysis on Twitter Data (Using NLTK – VADER)
📌 Project Description

This project performs Sentiment Analysis on Twitter data using Natural Language Processing (NLP) techniques in Python.

It analyzes tweets and classifies them into three categories:

Positive 😊

Negative 😡

Neutral 😐

The project uses NLTK and its built-in VADER (Valence Aware Dictionary and sEntiment Reasoner) sentiment analyzer.

🧰 Technologies Used

Python

Pandas

NLTK

VADER Sentiment Analyzer

📊 Dataset

File name: twitter_dataset.csv

Encoding: latin-1

The program automatically detects the tweet text column.

⚙️ How the Project Works

1️⃣ Load the Twitter dataset using Pandas.

2️⃣ Clean and standardize column names.

3️⃣ Automatically identify the tweet text column.

4️⃣ Initialize VADER Sentiment Analyzer from NLTK.

5️⃣ Calculate the compound sentiment score for each tweet.

6️⃣ Classify tweets based on compound score:

Positive → compound ≥ 0.05

Negative → compound ≤ -0.05

Neutral → between -0.05 and 0.05

7️⃣ Display sample predictions.

8️⃣ Provide a live user input sentiment prediction feature.

▶️ How to Run the Project
Step 1: Install Required Libraries
pip install pandas nltk

Step 2: Run the Program
python sentiment_analysis.py

Step 3: First-Time Setup

The program will automatically download:

nltk.download('vader_lexicon')

💡 Key Features

✔ Automatic dataset column detection
✔ Real-time tweet sentiment prediction
✔ Internship-friendly NLP implementation
✔ Clean and structured code
✔ Easy to extend with ML models

🧪 Example Output
Tweet: I love this new phone! 😍
Sentiment: Positive

Tweet: This service is terrible.
Sentiment: Negative

Tweet: The event was okay.
Sentiment: Neutral

🎯 Use Cases

Social Media Monitoring

Brand Reputation Analysis

Public Opinion Tracking

Customer Feedback Analysis

Election Sentiment Study

🎤 Interview Explanation (One-Line Answer)

"This project uses NLTK’s VADER sentiment analyzer to classify tweets into positive, negative, or neutral based on compound sentiment scores."

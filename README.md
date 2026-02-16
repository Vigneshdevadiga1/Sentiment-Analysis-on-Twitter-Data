# Sentiment-Analysis-on-Twitter-Data
Sentiment Analysis on Twitter Data (Using NLTK - VADER)
📌 Project Description
This project performs Sentiment Analysis on Twitter data using Natural Language Processing (NLP).
It classifies tweets into three categories:

Positive 😊
Negative 😡
Neutral 😐
The project uses the VADER (Valence Aware Dictionary and sEntiment Reasoner) sentiment analysis tool from the NLTK library.

🧰 Technologies Used
Python
Pandas
NLTK (Natural Language Toolkit)
VADER Sentiment Analyzer
📊 Dataset
Twitter dataset stored as: twitter_dataset.csv
The program automatically detects the tweet text column.
Encoding used: latin-1
⚙️ How the Project Works
Load the Twitter dataset using Pandas.
Clean and standardize column names.
Identify the tweet text column.
Use NLTK’s VADER Sentiment Analyzer.
Calculate sentiment score using the compound value.
Classify tweets as:
Positive (compound ≥ 0.05)
Negative (compound ≤ -0.05)
Neutral (between -0.05 and 0.05)
Display sample predictions.
Provide a live user input sentiment analysis tool.
▶️ How to Run the Project
Step 1: Install Required Libraries
Step 2: Run the Program
Step 3: First-Time Setup
The program will download:

💡 Features
✔ Automatic dataset column detection
✔ Real-time tweet sentiment prediction
✔ Internship-friendly NLP implementation
✔ Clean and structured code

🧪 Example Output
🎯 Use Cases
Social media monitoring
Brand reputation analysis
Public opinion tracking
Customer feedback analysis
🎤 Interview Explanation (One-Line)
"This project uses NLTK’s VADER sentiment analyzer to classify tweets into positive, negative, or neutral based on compound sentiment scores."

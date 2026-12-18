import pandas as pd

# Load dataset
data = pd.read_csv("sentiment.csv")

# Display dataset
print(data)

# Display first 5 rows
print(data.head())
from sklearn.feature_extraction.text import TfidfVectorizer

# Convert text into numerical values
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(data["text"])

print(X.toarray())
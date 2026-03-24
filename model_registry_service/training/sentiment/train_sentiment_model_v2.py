import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

texts = [
    "I love this product",
    "This is amazing",
    "Very good experience",
    "I hate this",
    "This is bad",
    "Very disappointing"
]

labels = [
    "positive",
    "positive",
    "positive",
    "negative",
    "negative",
    "negative"
]

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression())
])

model.fit(texts, labels)

current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "sentiment_model_v2.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print("Sentiment model v2 saved successfully.")
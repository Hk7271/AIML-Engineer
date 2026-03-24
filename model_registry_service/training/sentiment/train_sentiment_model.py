import pickle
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

labels = [1, 1, 1, 0, 0, 0] 

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression())
])


model.fit(texts, labels)


with open("training/sentiment/sentiment_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Sentiment model saved as sentiment_model.pkl")
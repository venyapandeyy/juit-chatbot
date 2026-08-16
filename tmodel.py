import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# --------------------------------
# 1. Load our training data
# --------------------------------

with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# --------------------------------
# 2. Prepare the data
# --------------------------------

questions = []
labels = []

for intent in data["intents"]:

    for pattern in intent["patterns"]:

        questions.append(pattern)
        labels.append(intent["tag"])


print("Number of training questions:", len(questions))
print("Number of intents:", len(set(labels)))


# --------------------------------
# 3. Convert text into numbers
# --------------------------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2)
)

X = vectorizer.fit_transform(questions)


# --------------------------------
# 4. Create the ML model
# --------------------------------

model = LogisticRegression(
    max_iter=1000
)


# --------------------------------
# 5. Train the model
# --------------------------------

model.fit(X, labels)


# --------------------------------
# 6. Save the model
# --------------------------------

with open("chatbot_model.pkl", "wb") as file:
    pickle.dump(model, file)


# Save the TF-IDF vectorizer too
with open("vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)


print("\nModel trained successfully! ✅")
print("Model saved as chatbot_model.pkl")
print("Vectorizer saved as vectorizer.pkl")
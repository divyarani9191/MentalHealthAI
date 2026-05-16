import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# load dataset
with open("responses.json","r",encoding="utf-8") as f:
    data = json.load(f)

texts = []
labels = []

for item in data:

    user_text = item["conversation"][0]["content"]

    label = item["emotion_category"]

    texts.append(user_text)

    labels.append(label)

# convert text to vectors
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(texts)

# train model
model = LogisticRegression(max_iter=200)

model.fit(X,labels)

# save model
pickle.dump(model,open("model.pkl","wb"))
pickle.dump(vectorizer,open("vectorizer.pkl","wb"))

print("Model trained successfully!")
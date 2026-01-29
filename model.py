import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load data
data = pd.read_csv("tickets.csv")

# Convert text to numbers
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(data['text'])

# Teach model
model = LogisticRegression()
model.fit(X, data['category'])

# Function to predict
def predict_category(text):
    text_vec = vectorizer.transform([text])
    return model.predict(text_vec)[0]
def auto_reply(category):
    if category == "Billing":
        return "We are checking your payment issue."
    elif category == "Technical":
        return "Our technical team is working on this."
    elif category == "Account":
        return "Please reset your password using the link."
    else:
        return "Thank you for your feedback!"


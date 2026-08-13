import re
from urllib.parse import urlparse

from sklearn.ensemble import RandomForestClassifier
import pandas as pd


# -----------------------------
# Feature Extraction
# -----------------------------

def extract_features(url):

    parsed = urlparse(url)

    hostname = parsed.hostname or ""

    features = [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("/"),
        url.count("@"),
        url.count("?"),
        url.count("="),
        int("https" in url.lower()),
        int(bool(re.search(r"\d+\.\d+\.\d+\.\d+", url))),
        len(hostname.split("."))
    ]

    return features


# -----------------------------
# Training Dataset
# -----------------------------

urls = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.microsoft.com",
    "https://www.wikipedia.org",
    "https://www.amazon.com",

    "http://login-account-verify.com",
    "http://secure-login-example.com",
    "http://paypal-security-example.com",
    "http://free-prize-example.com",
    "http://account-update-example.com"
]

# 0 = Legitimate
# 1 = Phishing

labels = [
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1
]


# -----------------------------
# Create Features
# -----------------------------

X = pd.DataFrame(
    [extract_features(url) for url in urls]
)

y = labels


# -----------------------------
# Train Machine Learning Model
# -----------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


# -----------------------------
# URL Prediction
# -----------------------------

print("=" * 45)
print("       PHISHING URL DETECTOR")
print("=" * 45)

url = input("\nEnter URL: ")

features = extract_features(url)

prediction = model.predict([features])[0]

confidence = model.predict_proba([features])[0].max()


# -----------------------------
# Display Result
# -----------------------------

print("\nAnalyzing URL...")

if prediction == 1:
    print("\n🚨 POTENTIAL PHISHING URL")
else:
    print("\n✅ LEGITIMATE URL")

print(f"Confidence: {confidence * 100:.2f}%")

print("\nScan Completed.")
# 🔐 Phishing URL Detection System

A Python-based machine learning project that analyzes URLs and predicts whether they are **legitimate or potentially phishing**.

## 📌 Description

Phishing websites are designed to trick users into providing sensitive information such as passwords, banking details, or personal data.

This project uses **Machine Learning and URL-based features** to classify a URL as legitimate or potentially phishing.

## 🚀 Features

* URL analysis
* Machine learning-based classification
* Detects suspicious URL characteristics
* Displays prediction confidence
* Simple command-line interface

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Random Forest
* Regular Expressions

## ▶️ Installation

Install the required libraries:

```bash
pip install pandas scikit-learn
```

## ▶️ Usage

Run the program:

```bash
python phishing_detector.py
```

Enter a URL when prompted.

## 💻 Sample Output

```text
=============================================
       PHISHING URL DETECTOR
=============================================

Enter URL: http://login-account-verify.com

Analyzing URL...

🚨 POTENTIAL PHISHING URL
Confidence: 90.00%

Scan Completed.
```

### Legitimate URL Example

```text
Enter URL: https://www.google.com

Analyzing URL...

✅ LEGITIMATE URL
Confidence: 90.00%

Scan Completed.
```

## 📂 Project Structure

```text
phishing-url-detector/
│
├── phishing_detector.py
├── README.md
└── requirements.txt
```

## ⚠️ Disclaimer

This project is intended for educational purposes only. The predictions are based on a simple demonstration dataset and should not be considered a production-grade phishing detection system.

## 🔮 Future Improvements

* Use a large real-world dataset
* Add a web-based dashboard
* Improve feature engineering
* Compare multiple ML algorithms
* Add real-time URL analysis
* Display confusion matrix and evaluation metrics

## 👨‍💻 Author

Your Name

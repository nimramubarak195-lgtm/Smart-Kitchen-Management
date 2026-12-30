
# 🛡️ AI-Powered Phishing Website Detector

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange" />
  <img src="https://img.shields.io/badge/Framework-Flask-black?logo=flask" />
  <img src="https://img.shields.io/badge/Status-In%20Development-yellow" />
</p>

## 📌 Project Overview

The **AI-Powered Phishing Website Detector** is a machine learning-based web application designed to identify potentially malicious and phishing websites.

Phishing websites are fraudulent websites created to imitate legitimate platforms and trick users into sharing sensitive information such as passwords, banking details, and personal credentials.

This project uses Machine Learning algorithms to analyse URL characteristics and predict whether a website is potentially legitimate or phishing.

The system aims to provide users with an additional layer of awareness and protection while browsing the internet.

## 🎯 Objectives

- Identify potentially phishing websites using Machine Learning.
- Analyse suspicious URL characteristics.
- Provide quick website risk predictions.
- Improve awareness about online phishing attacks.
- Develop an easy-to-use web interface for URL analysis.

## ✨ Key Features

- 🔍 **URL Analysis:** Accepts website URLs for inspection.
- 🤖 **ML-Based Detection:** Uses a trained classification model.
- 🛡️ **Phishing Prediction:** Identifies potentially suspicious URLs.
- 📊 **Feature Analysis:** Examines URL length, special characters, HTTPS usage and other URL properties.
- 🌐 **User-Friendly Interface:** Simple web application for entering URLs.
- ⚡ **Quick Results:** Displays predictions after URL analysis.
- 📈 **Model Evaluation:** Supports accuracy, precision, recall and F1-score evaluation.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Flask | Backend development |
| HTML | Webpage structure |
| CSS | Webpage styling |
| JavaScript | Frontend interaction |
| Matplotlib | Data visualisation |
| Joblib | Model saving and loading |

## 🏗️ System Architecture

```text
             USER
               |
               v
       Enter Website URL
               |
               v
       Flask Web Application
               |
               v
        URL Preprocessing
               |
               v
       Feature Extraction
               |
               v
       Trained ML Model
               |
               v
       Classification Process
               |
          +----+----+
          |         |
          v         v
      Legitimate  Phishing
          |         |
          +----+----+
               |
               v
        Display Prediction
               |
               v
             USER
```

## ⚙️ Methodology

### 1. Dataset Collection

Collect a labelled dataset containing legitimate and phishing URLs from suitable research datasets or trusted public sources.

### 2. Data Preprocessing

- Remove duplicate records.
- Handle missing values.
- Clean URL data.
- Prepare labels for classification.

### 3. Feature Extraction

Extract relevant URL characteristics, such as:

- URL length.
- Number of dots.
- Number of special characters.
- Presence of an IP address.
- Presence of suspicious keywords.
- HTTPS indicator.
- Number of subdomains.

### 4. Model Training

Train a classification algorithm using the extracted features.

Possible algorithms:

- Logistic Regression
- Decision Tree
- Random Forest

### 5. Model Evaluation

Evaluate the model using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### 6. Web Application Development

Develop a Flask-based interface where users can enter URLs and receive predictions from the trained model.

## 📁 Project Structure

```text
AI-Phishing-Website-Detector/
│
├── app.py
│
├── model/
│   ├── phishing_model.pkl
│   └── feature_scaler.pkl
│
├── dataset/
│   └── phishing_dataset.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
├── notebooks/
│   └── model_training.ipynb
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

*Note: This is the proposed folder structure. Files and directories should be created as the project is implemented.*

## 💻 Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python 3.10 or above
- VS Code
- Git
- Web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/AI-Phishing-Website-Detector.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Phishing-Website-Detector
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

*The application will run once the Flask backend, trained model and frontend have been implemented.*

## 📸 Screenshots

Add actual screenshots of your implemented application here.

### 1. Home Page

![Home Page](screenshots/homepage.png)

### 2. URL Input Interface

![URL Input](screenshots/url-input.png)

### 3. Prediction Result

![Prediction Result](screenshots/prediction-result.png)

### 4. Model Performance Dashboard

![Model Dashboard](screenshots/model-dashboard.png)

## 📊 Expected Output

The application is designed to display a prediction based on the URL submitted by the user.

Example output format:

```text
Website URL: [Entered URL]

Analysis Result: [Model Prediction]

Prediction:
[Potentially Legitimate / Potentially Phishing]

Risk Indicators:
[Relevant extracted URL features]
```

Actual predictions and model performance will be documented after implementation and testing.

## 🔮 Future Scope

- Integrate Deep Learning models for advanced detection.
- Develop a browser extension for real-time URL checking.
- Add QR-code phishing detection.
- Include website domain and reputation checks.
- Improve detection of newly emerging phishing patterns.
- Develop a mobile application.
- Add explainable AI for better prediction transparency.

## 👥 Team Members

| S.No. | Name | Responsibility |
|---|---|---|
| 1 | [Member 1 Name] | Dataset Collection and ML Model |
| 2 | [Member 2 Name] | Frontend and Backend Development |
| 3 | [Member 3 Name] | Model Integration, Testing and Documentation |

## 🎓 Academic Information

**Project Type:** Mini Project

**Department:** Computer Science and Engineering (AI & ML)

**Semester:** 3rd Semester

**Project Domain:** Artificial Intelligence and Machine Learning

## ⚠️ Disclaimer

This project is developed for educational and research purposes.

The predictions generated by the Machine Learning model should not be treated as a guarantee of website safety. Users should avoid entering sensitive information on websites they do not trust.

## 🤝 Contribution

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a pull request.

## 📄 License

This project is intended for educational purposes. A suitable open-source license can be added when the repository is published.

---

<p align="center">
  <b>🛡️ Stay Alert. Stay Secure. Think Before You Click!</b>
</p>

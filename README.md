# Email Spam Classifier

A modern Streamlit web application that classifies email text as spam or legitimate using NLP preprocessing, TF-IDF vectorization, and a trained Bernoulli Naive Bayes model.

The application provides explainable AI insights, spam probability analysis, suspicious keyword detection, cyber-security warnings, interactive visualizations, prediction history, and downloadable PDF reports.

---

# Features

* Clean and modern Streamlit dashboard with responsive bordered sections
* Spam and legitimate prediction cards with confidence score
* Spam probability meter with green, orange, and red risk levels
* Explainable AI showing suspicious and safe keywords influencing the prediction
* Top important TF-IDF keywords visualization
* Word Cloud generated from processed email text
* Email statistics including:

  * Word count
  * Character count
  * URLs
  * Email addresses
  * Phone numbers
  * Numeric values
  * Special symbols
* Risk indicator badges:

  * Contains URL
  * Phone Number
  * Money Mention
  * ALL CAPS
  * Urgent Language
  * Personal Information Request
* Suspicious URL detection using heuristic analysis
* Cyber Security Warning panel for spam emails
* Session-based prediction history (last 10 predictions)
* Downloadable PDF report with prediction summary and statistics

---

# Tech Stack

* Python 3.11+
* Streamlit
* Scikit-learn
* NLTK
* TF-IDF Vectorization
* Pandas
* Plotly
* WordCloud
* FPDF

---

# Project Structure

```text
.
├── app.py                 # Main Streamlit application
├── model.pkl              # Trained Bernoulli Naive Bayes model
├── tfidf.pkl              # TF-IDF vectorizer
├── spam.csv               # Dataset
├── requirements.txt       # Dependencies
├── .streamlit/
│   └── config.toml        # Streamlit theme
└── src/
    ├── analyzer.py        # Email statistics & risk analysis
    ├── predictor.py       # Prediction & explainability
    ├── preprocessing.py   # NLP preprocessing
    ├── reporting.py       # PDF report generation
    ├── ui.py              # UI components & styling
    └── visualization.py   # Charts & Word Cloud
```

---

# Prerequisites

Before running the project, ensure you have:

* Python 3.11 or later
* pip (Python Package Manager)
* Git (optional, for cloning the repository)

Verify Python installation:

```bash
python --version
```

or

```bash
python3 --version
```

---

# Installation

## Windows

### Step 1: Clone the repository

```bash
git clone <repository-url>
```

or download the ZIP file and extract it.

### Step 2: Navigate to the project folder

```bash
cd Email-Spam-Classifier
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Command Prompt (CMD)

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate the environment again.

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

---

## macOS / Linux

### Step 1: Clone the repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the project folder

```bash
cd Email-Spam-Classifier
```

### Step 3: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 4: Activate the environment

```bash
source venv/bin/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

---

# Running the Application

Once the application starts successfully, Streamlit will display:

```
Local URL:
http://localhost:8501
```

Open the URL in your browser to access the Email Spam Classifier.

---

# Usage

1. Enter or paste the email text into the input box.
2. Click **Predict**.
3. View:

   * Prediction (Spam / Legitimate)
   * Confidence Score
   * Spam Probability
   * Suspicious & Safe Keywords
   * Risk Indicators
   * Email Statistics
   * Top Keywords Chart
   * Word Cloud
4. If the email is classified as spam, review the Cyber Security Warning panel.
5. Download the generated PDF report if required.

---

# Model Details

| Component       | Details                     |
| --------------- | --------------------------- |
| Algorithm       | Bernoulli Naive Bayes       |
| Vectorizer      | TF-IDF                      |
| Dataset         | spam.csv                    |
| Notebook        | Email_Spam_Classifier.ipynb |
| Model File      | model.pkl                   |
| Vectorizer File | tfidf.pkl                   |

---

# Notes

* Prediction history is stored only for the current Streamlit session.
* The Word Cloud feature requires the `wordcloud` package.
* The application is designed for educational and research purposes.
* Predictions are based on a machine learning model and should not replace enterprise-grade email security systems.

---

# Future Enhancements

* Deep Learning (LSTM/BERT) based spam classification
* Real-time email inbox integration
* Multi-language spam detection
* Email attachment scanning
* QR code and phishing URL detection
* User feedback mechanism for continuous model improvement

---

# License

This project is intended for educational purposes and academic demonstrations.

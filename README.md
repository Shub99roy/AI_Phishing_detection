# 🔐 AI-Based Phishing URL Detection System

A full-stack **Cybersecurity + Machine Learning project** that detects whether a given URL is **Phishing or Legitimate** using intelligent feature-based analysis and a trained ML model.

> 🚀 Built with **Python, Scikit-learn, Flask, HTML, CSS (Mac Liquid Glass UI)**

---

## 🧠 Project Overview

Phishing attacks are one of the most common cybersecurity threats today. This system allows users to:

✅ Enter any website URL  
✅ Instantly detect if it is **Phishing or Legitimate**  
✅ View confidence scores from the ML model  
✅ Use a clean **MacOS-style glass UI**  
✅ Run it as a **live web application**

---

## 🖥️ User Interface Preview

### 🔹 Home Page
![Home](assets/home.png)

### 🔹 Result Page
![Result](assets/result.png)

---

## ⚙️ Tech Stack

| Layer | Technology |
|--------|------------|
| Programming | Python |
| Machine Learning | Scikit-learn (RandomForest) |
| Backend | Flask |
| Frontend | HTML, CSS, Tailwind |
| UI Style | Mac Liquid Glass |
| Dataset | Phishing & Legitimate URLs |
| Version Control | Git & GitHub |

---

## 🧬 How It Works

1️⃣ User enters a URL  
2️⃣ System extracts security features such as:
- URL length  
- Special characters  
- Subdomains  
- HTTPS usage  
- Suspicious words  

3️⃣ Features are passed to a **trained ML model**  
4️⃣ Model predicts:
- ✅ Legitimate  
- ⚠️ Phishing  

5️⃣ Result is displayed with **confidence percentage**

---

## 📂 Project Structure

phishing-detector/
│
├── data/
│ └── phishing_dataset.csv
├── models/
│ └── phishing_model.joblib
├── phishing_detector/
│ ├── app.py
│ ├── train.py
│ ├── predictor.py
│ ├── features.py
│ ├── data_loader.py
│ └── templates/
│ ├── index.html
│ └── result.html
├── assets/
│ ├── home.png
│ └── result.png
├── requirements.txt
└── README.md


---

## 🏃 How To Run This Project

### ✅ 1. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate

✅ 2. Install Dependencies
pip install -r requirements.txt

✅ 3. Train the ML Model
python -m phishing_detector.train

✅ 4. Run the Web App
python -m phishing_detector.app


Open in browser:

http://127.0.0.1:5000

✅ Example Test URLs
Legitimate:
https://github.com/login
https://google.com

Phishing:
http://secure-faceb00k.com/ow9lah0o9av8
http://secure-paypa1-login.com/session

📊 Model Performance

Algorithm Used: Random Forest

Accuracy: 90%+ on balanced dataset

Works on both short & long phishing URLs

🎯 Key Features

✔ Live URL scanning
✔ Instant phishing detection
✔ Glass morphism Mac UI
✔ ML-powered predictions
✔ Resume & internship ready
✔ Cybersecurity + AI Project

👨‍💻 Developed By

Shubham Roy
Cybersecurity & AI Enthusiast
GitHub: https://github.com/Shub99roy

⚠️ Disclaimer

This tool is for educational and research purposes only.
Do not use it as the sole decision-maker for financial or security actions.

⭐ If you like this project, don’t forget to star the repository!
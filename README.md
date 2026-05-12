# 🏥 Medical Disease Prediction System

An AI-powered web application that predicts potential diseases based on user symptoms using a **Decision Tree Classifier**. Built with **Flask**, **Scikit-learn**, **HTML/CSS/Bootstrap**.

---

## 📋 Features

| Feature | Description |
|---------|-------------|
| 🔍 Disease Prediction | Select symptoms → Get AI-powered disease prediction with confidence score |
| ⚠️ Precautions | View disease-specific precautions and health tips |
| 🩺 Doctor Recommendation | Get matched with the right specialist |
| 🤖 Health Chatbot | Rule-based chatbot for health queries (no API needed) |
| 📄 PDF Reports | Download comprehensive health reports |
| 📊 Evaluation Dashboard | View model accuracy, precision, recall, F1-score, confusion matrix |

---

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **ML**: Scikit-learn (Decision Tree Classifier)
- **Data**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **PDF**: FPDF2
- **Database**: CSV files

---

## 📁 Project Structure

```
Medical_Disease_Prediction/
├── app.py                  # Main Flask application (all routes)
├── train_model.py          # ML model training script
├── requirements.txt        # Python dependencies
├── README.md               # This file
│
├── dataset/
│   └── disease_symptoms.csv    # Disease-symptom dataset (100 rows, 20 diseases)
│
├── model/
│   ├── disease_model.pkl       # Trained Decision Tree model
│   ├── symptom_list.pkl        # List of symptom feature names
│   └── metrics.json            # Evaluation metrics
│
├── static/
│   ├── css/
│   │   └── style.css           # Custom CSS (dark theme, glassmorphism)
│   ├── images/
│   │   ├── confusion_matrix.png    # Generated confusion matrix
│   │   └── feature_importance.png  # Generated feature importance chart
│   └── reports/                # Generated PDF reports
│
├── templates/
│   ├── base.html           # Base template (navbar + footer)
│   ├── index.html           # Home page
│   ├── prediction.html      # Disease prediction page
│   ├── chatbot.html         # Health chatbot page
│   ├── evaluation.html      # Model evaluation dashboard
│   └── about.html           # About project page
│
└── utils/
    ├── __init__.py          # Makes utils a Python package
    ├── precautions.py       # Disease precautions dictionary
    ├── doctors.py           # Doctor specialization mapping
    ├── chatbot_logic.py     # Rule-based chatbot logic
    └── pdf_generator.py     # PDF report generator
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone/Download the Project
```bash
cd Medical_Disease_Prediction
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Train the Model
```bash
python train_model.py
```
This will:
- Load the CSV dataset
- Train the Decision Tree model
- Save the model as `model/disease_model.pkl`
- Generate confusion matrix and feature importance charts
- Save evaluation metrics

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open in Browser
```
http://localhost:5000
```

---

## 📊 Model Details

| Parameter | Value |
|-----------|-------|
| Algorithm | Decision Tree Classifier |
| Criterion | Gini Impurity |
| Max Depth | 10 |
| Train/Test Split | 80/20 |
| Features | 20 symptoms (binary: 0 or 1) |
| Classes | 20 diseases |

---

## 🎓 Interview Questions & Answers

**Q: What ML algorithm did you use and why?**
A: Decision Tree Classifier — it's interpretable, requires no feature scaling, handles binary features well, and provides feature importance scores.

**Q: How does the prediction work?**
A: User selects symptoms → binary feature vector is created → trained model predicts disease → confidence score from predict_proba().

**Q: How did you evaluate the model?**
A: Using accuracy, precision, recall, F1-score (weighted average for multi-class), and confusion matrix visualization.

**Q: What is the chatbot approach?**
A: Rule-based keyword matching — no external API. User messages are matched against predefined patterns for diseases, precautions, and health tips.

---

## 📝 Resume Description

> Developed a **Medical Disease Prediction System** using Python Flask and Scikit-learn. Implemented a **Decision Tree Classifier** trained on a disease-symptom dataset to predict 20+ diseases with high accuracy. Built features including symptom-based prediction with confidence scores, rule-based health chatbot, PDF report generation, and a model evaluation dashboard. Frontend built with HTML/CSS/Bootstrap.

---

## 🔮 Future Enhancements

- Use Random Forest or XGBoost for better accuracy
- Add NLP-based chatbot with transformer models
- Deploy on cloud (AWS/Heroku/Railway)
- Add user authentication and prediction history
- Use a larger real-world medical dataset
- Add multi-language support

---

## ⚠️ Disclaimer

This project is for **educational purposes only**. It is NOT a substitute for professional medical advice. Always consult a qualified healthcare professional for diagnosis and treatment.

---

## 📄 License

This project is open-source and available for educational use.

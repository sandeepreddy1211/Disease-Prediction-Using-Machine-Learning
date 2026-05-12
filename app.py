"""
===========================================================
FILE: app.py
===========================================================
PURPOSE:
    Main Flask web application with user authentication.

ROUTES:
    /               → Home Page
    /register       → User Registration
    /login          → User Login
    /logout         → Logout
    /profile        → User Profile & Report History
    /predict        → Disease Prediction Page
    /predict-result → Handle prediction form (POST)
    /chatbot        → Health Chatbot Page
    /chat           → Handle chat messages (AJAX POST)
    /evaluation     → Model Evaluation Dashboard
    /download-report→ Download PDF report
===========================================================
"""

# ===== IMPORT LIBRARIES =====
from flask import (
    Flask, render_template, request,
    jsonify, send_file, url_for,
    session, redirect, flash
)
import pickle
import numpy as np
import json
import os
import uuid

# Import our custom utility modules
from utils.precautions import get_precautions
from utils.doctors import get_doctor
from utils.chatbot_logic import get_chatbot_response
from utils.pdf_generator import generate_report
from utils.database import init_db, register_user, login_user, get_user_by_id, save_report, get_user_reports

# ===== CREATE FLASK APP =====
app = Flask(__name__)
app.secret_key = "medipredict_secret_key_2025"  # Required for sessions

# ===== INITIALIZE DATABASE =====
init_db()

# ===== LOAD THE TRAINED MODEL =====
try:
    with open("model/disease_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("model/symptom_list.pkl", "rb") as f:
        symptom_list = pickle.load(f)
    with open("model/metrics.json", "r") as f:
        metrics = json.load(f)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("ERROR: Model not found! Run 'python train_model.py' first.")
    model = None
    symptom_list = []
    metrics = {}


# ===================================================
# ROUTE: HOME PAGE
# ===================================================
@app.route("/")
def home():
    return render_template("index.html")


# ===================================================
# ROUTE: REGISTER
# ===================================================
@app.route("/register", methods=["GET", "POST"])
def register_page():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not name or not email or not password:
            return render_template("register.html", error="All fields are required.")
        if len(password) < 6:
            return render_template("register.html", error="Password must be at least 6 characters.")

        success, message = register_user(name, email, password)
        if success:
            return render_template("login.html", success="Registration successful! Please login.")
        else:
            return render_template("register.html", error=message)

    return render_template("register.html")


# ===================================================
# ROUTE: LOGIN
# ===================================================
@app.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        user = login_user(email, password)
        if user:
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            return redirect("/profile")
        else:
            return render_template("login.html", error="Invalid email or password.")

    return render_template("login.html")


# ===================================================
# ROUTE: LOGOUT
# ===================================================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ===================================================
# ROUTE: PROFILE
# ===================================================
@app.route("/profile")
def profile_page():
    if "user_id" not in session:
        return redirect("/login")

    user = get_user_by_id(session["user_id"])
    if not user:
        session.clear()
        return redirect("/login")

    reports = get_user_reports(session["user_id"])
    return render_template("profile.html", user=user, reports=reports)


# ===================================================
# ROUTE: PREDICTION PAGE
# ===================================================
@app.route("/predict")
def predict_page():
    formatted_symptoms = [
        {"value": s, "label": s.replace("_", " ")}
        for s in symptom_list
    ]
    return render_template("prediction.html", symptoms=formatted_symptoms)


# ===================================================
# ROUTE: PREDICTION RESULT
# ===================================================
@app.route("/predict-result", methods=["POST"])
def predict_result():
    if model is None:
        return render_template("prediction.html",
            symptoms=[], error="Model not loaded. Run train_model.py first.")

    selected_symptoms = request.form.getlist("symptoms")

    if not selected_symptoms:
        formatted_symptoms = [
            {"value": s, "label": s.replace("_", " ")}
            for s in symptom_list
        ]
        return render_template("prediction.html",
            symptoms=formatted_symptoms,
            error="Please select at least one symptom.")

    # Create feature vector
    feature_vector = [1 if s in selected_symptoms else 0 for s in symptom_list]
    features = np.array(feature_vector).reshape(1, -1)

    # Predict
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    confidence = max(probabilities) * 100

    precautions = get_precautions(prediction)
    doctor_info = get_doctor(prediction)

    result = {
        "disease": prediction,
        "confidence": round(confidence, 1),
        "symptoms": selected_symptoms,
        "precautions": precautions,
        "doctor": doctor_info
    }

    # Generate PDF
    filename = f"health_report_{uuid.uuid4().hex[:8]}.pdf"
    save_path = os.path.join("static", "reports", filename)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    generate_report(
        symptoms=selected_symptoms,
        disease=prediction,
        confidence=round(confidence, 1),
        precautions=precautions,
        doctor_info=doctor_info,
        save_path=save_path
    )
    result["pdf_filename"] = filename

    # Save result JSON for non-logged-in download
    result_file = os.path.join("static", "reports", "last_result.json")
    result_to_save = {**result}
    result_to_save["pdf_filename"] = filename
    with open(result_file, "w") as f:
        json.dump(result_to_save, f)

    # If user is logged in, save report to database
    if "user_id" in session:
        save_report(
            user_id=session["user_id"],
            disease=prediction,
            confidence=round(confidence, 1),
            symptoms=selected_symptoms,
            precautions=precautions,
            doctor=doctor_info,
            pdf_filename=filename
        )

    return render_template("prediction.html",
        symptoms=[{"value": s, "label": s.replace("_", " ")} for s in symptom_list],
        result=result,
        selected=selected_symptoms)


# ===================================================
# ROUTE: DOWNLOAD PDF REPORT (from prediction page)
# ===================================================
@app.route("/download-report")
def download_report():
    try:
        with open("static/reports/last_result.json", "r") as f:
            result = json.load(f)
        filename = result.get("pdf_filename")
        if filename:
            path = os.path.join("static", "reports", filename)
            if os.path.exists(path):
                return send_file(path, as_attachment=True, download_name=filename)
        return "Report not found.", 404
    except FileNotFoundError:
        return "No prediction result found. Please make a prediction first.", 404


# ===================================================
# ROUTE: DOWNLOAD REPORT BY FILENAME (from profile)
# ===================================================
@app.route("/download-report/<filename>")
def download_report_file(filename):
    path = os.path.join("static", "reports", filename)
    if os.path.exists(path):
        return send_file(path, as_attachment=True, download_name=filename)
    return "Report not found.", 404


# ===================================================
# ROUTE: CHATBOT PAGE
# ===================================================
@app.route("/chatbot")
def chatbot_page():
    return render_template("chatbot.html")


# ===================================================
# ROUTE: CHAT API
# ===================================================
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    response = get_chatbot_response(user_message)
    return jsonify({"response": response})


# ===================================================
# ROUTE: EVALUATION DASHBOARD
# ===================================================
@app.route("/evaluation")
def evaluation_page():
    return render_template("evaluation.html", metrics=metrics)


# ===================================================
# RUN THE APP
# ===================================================
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

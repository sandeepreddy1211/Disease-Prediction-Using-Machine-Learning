"""
===========================================================
FILE: utils/precautions.py
PURPOSE: Precautions dictionary for predicted diseases
===========================================================
"""

PRECAUTIONS = {
    "Flu": ["Take rest and stay hydrated", "Drink warm fluids", "Use fever reducers", "Wash hands frequently", "Avoid close contact"],
    "Common_Cold": ["Get plenty of rest", "Drink lots of fluids", "Use saline nasal drops", "Gargle with warm salt water", "Use a humidifier"],
    "Diabetes": ["Monitor blood sugar regularly", "Reduce sugar intake", "Exercise 30 min daily", "Drink plenty of water", "Follow balanced diet"],
    "Malaria": ["Use mosquito nets", "Apply mosquito repellent", "Take antimalarial medication", "Eliminate standing water", "Wear long sleeves"],
    "Typhoid": ["Drink boiled water only", "Eat freshly cooked food", "Wash hands before eating", "Avoid street food", "Get vaccinated"],
    "Dengue": ["Use mosquito repellents", "Stay hydrated with ORS", "Monitor platelet count", "Avoid aspirin", "Rest well"],
    "Pneumonia": ["Complete antibiotics course", "Get plenty of rest", "Stay hydrated", "Use a humidifier", "Get vaccinated"],
    "Gastroenteritis": ["Stay hydrated with ORS", "Eat bland foods (BRAT diet)", "Avoid dairy and spicy foods", "Wash hands thoroughly", "Rest well"],
    "Migraine": ["Avoid bright lights", "Rest in dark room", "Stay hydrated", "Manage stress", "Track food triggers"],
    "Tuberculosis": ["Complete TB medication", "Cover mouth when coughing", "Good room ventilation", "Eat protein-rich food", "Avoid alcohol"],
    "Hypertension": ["Reduce salt intake", "Exercise regularly", "Monitor blood pressure", "Manage stress", "Avoid smoking"],
    "Arthritis": ["Gentle stretching exercises", "Apply hot/cold packs", "Maintain healthy weight", "Anti-inflammatory meds", "Avoid repetitive movements"],
    "Chickenpox": ["Keep rash clean and dry", "Avoid scratching", "Use calamine lotion", "Stay isolated", "Lukewarm baths"],
    "Jaundice": ["Rest well", "Drink plenty of fluids", "Low-fat high-fiber diet", "Avoid alcohol", "Take medications on time"],
    "Asthma": ["Carry rescue inhaler", "Avoid dust and smoke", "Take preventive meds", "Practice breathing exercises", "Keep area clean"],
    "Urinary_Tract_Infection": ["Drink 8-10 glasses water", "Complete antibiotics", "Maintain hygiene", "Don't hold urine", "Drink cranberry juice"],
    "Sinusitis": ["Steam inhalation", "Warm face compress", "Saline nasal spray", "Stay hydrated", "Avoid cold environments"],
    "Bronchitis": ["Avoid smoking", "Use humidifier", "Take cough suppressants", "Drink warm fluids", "Rest well"],
    "Anemia": ["Eat iron-rich foods", "Take iron supplements", "Include Vitamin C foods", "Avoid tea with meals", "Regular blood tests"],
    "Allergic_Reaction": ["Avoid allergens", "Take antihistamines", "Carry epinephrine", "Medical alert bracelet", "Close windows in pollen season"],
    "Food_Poisoning": ["Stay hydrated", "Rest your stomach", "Eat bland foods when ready", "Wash hands before cooking", "See doctor if persistent"],
    "Heat_Stroke": ["Move to cool area", "Apply cold water", "Drink cool water slowly", "Remove excess clothing", "Seek emergency help"],
    "Conjunctivitis": ["Wash hands frequently", "Don't rub eyes", "Use prescribed eye drops", "Don't share towels", "Clean eyes with warm water"]
}

def get_precautions(disease_name):
    """Get precautions for a given disease."""
    return PRECAUTIONS.get(disease_name, ["Consult a doctor", "Stay hydrated", "Monitor symptoms", "Maintain hygiene", "Follow balanced diet"])

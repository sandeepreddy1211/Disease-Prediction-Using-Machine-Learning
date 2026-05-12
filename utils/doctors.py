"""
===========================================================
FILE: utils/doctors.py
PURPOSE: Maps diseases to recommended doctor specializations
===========================================================
"""

DOCTOR_MAP = {
    "Flu": {"specialist": "General Physician", "description": "Treats common illnesses like flu and fever"},
    "Common_Cold": {"specialist": "General Physician", "description": "Handles common cold and viral infections"},
    "Diabetes": {"specialist": "Endocrinologist", "description": "Specializes in hormonal and metabolic disorders"},
    "Malaria": {"specialist": "Infectious Disease Specialist", "description": "Treats vector-borne diseases"},
    "Typhoid": {"specialist": "Infectious Disease Specialist", "description": "Handles bacterial infections"},
    "Dengue": {"specialist": "Infectious Disease Specialist", "description": "Treats mosquito-borne diseases"},
    "Pneumonia": {"specialist": "Pulmonologist", "description": "Specializes in lung and respiratory diseases"},
    "Gastroenteritis": {"specialist": "Gastroenterologist", "description": "Treats digestive system disorders"},
    "Migraine": {"specialist": "Neurologist", "description": "Specializes in brain and nervous system"},
    "Tuberculosis": {"specialist": "Pulmonologist", "description": "Treats chronic lung infections"},
    "Hypertension": {"specialist": "Cardiologist", "description": "Specializes in heart and blood vessels"},
    "Arthritis": {"specialist": "Rheumatologist", "description": "Treats joint and autoimmune diseases"},
    "Chickenpox": {"specialist": "Dermatologist", "description": "Specializes in skin conditions"},
    "Jaundice": {"specialist": "Hepatologist", "description": "Treats liver-related diseases"},
    "Asthma": {"specialist": "Pulmonologist", "description": "Handles respiratory conditions"},
    "Urinary_Tract_Infection": {"specialist": "Urologist", "description": "Treats urinary system disorders"},
    "Sinusitis": {"specialist": "ENT Specialist", "description": "Treats ear, nose, and throat conditions"},
    "Bronchitis": {"specialist": "Pulmonologist", "description": "Treats bronchial infections"},
    "Anemia": {"specialist": "Hematologist", "description": "Specializes in blood disorders"},
    "Allergic_Reaction": {"specialist": "Allergist/Immunologist", "description": "Treats allergies and immune disorders"},
    "Food_Poisoning": {"specialist": "Gastroenterologist", "description": "Handles food-related digestive issues"},
    "Heat_Stroke": {"specialist": "Emergency Medicine", "description": "Handles heat-related emergencies"},
    "Conjunctivitis": {"specialist": "Ophthalmologist", "description": "Treats eye-related conditions"}
}

def get_doctor(disease_name):
    """Get recommended doctor specialization for a disease."""
    default = {"specialist": "General Physician", "description": "Consult a general doctor for initial diagnosis"}
    return DOCTOR_MAP.get(disease_name, default)

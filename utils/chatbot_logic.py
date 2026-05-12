"""
===========================================================
FILE: utils/chatbot_logic.py
PURPOSE: Rule-based health chatbot logic (no API needed)
===========================================================
"""

from utils.precautions import PRECAUTIONS

# Knowledge base for the chatbot
DISEASE_INFO = {
    "flu": "Influenza (flu) is a viral infection that attacks your respiratory system. It spreads through droplets when infected people cough or sneeze.",
    "common_cold": "The common cold is a viral infection of the upper respiratory tract. It is usually harmless and resolves within 7-10 days.",
    "diabetes": "Diabetes is a chronic condition where the body cannot properly process blood sugar (glucose). Type 2 is the most common form.",
    "malaria": "Malaria is caused by Plasmodium parasites transmitted through mosquito bites. It causes high fever and chills.",
    "typhoid": "Typhoid is a bacterial infection caused by Salmonella typhi, spread through contaminated food and water.",
    "dengue": "Dengue is a mosquito-borne viral disease causing high fever, severe headaches, and joint pain.",
    "pneumonia": "Pneumonia is an infection that inflames air sacs in one or both lungs, which may fill with fluid.",
    "gastroenteritis": "Gastroenteritis is inflammation of the stomach and intestines, commonly called stomach flu.",
    "migraine": "Migraine is a neurological condition causing intense, throbbing headaches often with nausea and light sensitivity.",
    "tuberculosis": "Tuberculosis (TB) is a bacterial infection that primarily affects the lungs. It spreads through airborne droplets.",
    "hypertension": "Hypertension (high blood pressure) is when blood pressure is consistently too high, putting strain on the heart.",
    "arthritis": "Arthritis causes joint inflammation leading to pain, swelling, and reduced range of motion.",
    "chickenpox": "Chickenpox is a highly contagious viral infection causing an itchy, blister-like rash on the skin.",
    "jaundice": "Jaundice causes yellowing of the skin and eyes due to high bilirubin levels, often indicating liver problems.",
    "asthma": "Asthma is a chronic condition where airways narrow and swell, making breathing difficult.",
    "urinary_tract_infection": "UTI is an infection in any part of the urinary system, most commonly in the bladder.",
    "sinusitis": "Sinusitis is inflammation of the sinuses causing congestion, facial pain, and headache.",
    "bronchitis": "Bronchitis is inflammation of the bronchial tubes causing cough and mucus production.",
    "anemia": "Anemia is a condition where you lack enough healthy red blood cells to carry oxygen to tissues.",
    "allergic_reaction": "An allergic reaction occurs when the immune system overreacts to a harmless substance.",
    "food_poisoning": "Food poisoning is illness caused by eating contaminated food, leading to nausea and diarrhea.",
    "heat_stroke": "Heat stroke is a condition caused by overheating, usually from prolonged exposure to high temperatures.",
    "conjunctivitis": "Conjunctivitis (pink eye) is inflammation of the eye's outer membrane causing redness and discharge."
}

HEALTHY_HABITS = [
    "Drink at least 8 glasses of water daily to stay hydrated.",
    "Exercise for at least 30 minutes every day.",
    "Get 7-8 hours of sleep each night for better health.",
    "Eat a balanced diet rich in fruits and vegetables.",
    "Wash your hands frequently to prevent infections.",
    "Avoid smoking and limit alcohol consumption.",
    "Practice stress management through meditation or yoga.",
    "Get regular health checkups at least once a year.",
    "Maintain a healthy body weight through diet and exercise.",
    "Limit screen time and take breaks every 30 minutes."
]

GREETINGS = ["hello", "hi", "hey", "greetings", "good morning", "good evening"]
THANKS = ["thank you", "thanks", "appreciate", "helpful"]


def get_chatbot_response(user_message):
    """
    Process user message and return appropriate response.
    Uses keyword matching for rule-based responses.
    """
    # Convert to lowercase for easier matching
    msg = user_message.lower().strip()
    
    # Check for greetings
    if any(greet in msg for greet in GREETINGS):
        return "Hello! 👋 I'm your Health Assistant. I can help you with:\n• Disease information\n• Health precautions\n• Healthy lifestyle tips\n\nTry asking me about a disease or type 'healthy habits'!"
    
    # Check for thanks
    if any(thank in msg for thank in THANKS):
        return "You're welcome! 😊 Stay healthy and feel free to ask me anything else about health!"
    
    # Check for healthy habits
    if "habit" in msg or "healthy" in msg or "lifestyle" in msg or "tips" in msg:
        import random
        selected = random.sample(HEALTHY_HABITS, min(4, len(HEALTHY_HABITS)))
        response = "🌿 Here are some healthy habits:\n\n"
        for i, habit in enumerate(selected, 1):
            response += f"{i}. {habit}\n"
        return response
    
    # Check for precaution queries
    if "precaution" in msg or "prevention" in msg or "prevent" in msg or "care" in msg:
        for disease in PRECAUTIONS:
            if disease.lower().replace("_", " ") in msg:
                precs = PRECAUTIONS[disease]
                response = f"⚠️ Precautions for {disease.replace('_', ' ')}:\n\n"
                for i, p in enumerate(precs, 1):
                    response += f"{i}. {p}\n"
                return response
        return "Please specify a disease name. For example: 'precautions for diabetes'"
    
    # Check for disease information
    for disease, info in DISEASE_INFO.items():
        disease_clean = disease.replace("_", " ")
        if disease_clean in msg or disease in msg:
            precs = PRECAUTIONS.get(disease.capitalize(), PRECAUTIONS.get(disease.title().replace(" ", "_"), []))
            response = f"📋 **{disease_clean.title()}**\n\n{info}\n"
            if precs:
                response += "\n⚠️ Precautions:\n"
                for i, p in enumerate(precs, 1):
                    response += f"  {i}. {p}\n"
            return response
    
    # Check for symptom queries
    symptom_keywords = ["fever", "cough", "headache", "pain", "nausea", "rash", "fatigue", "dizziness"]
    if any(s in msg for s in symptom_keywords):
        return "🩺 It sounds like you're describing symptoms. For a proper diagnosis, please visit our **Disease Prediction** page where you can select your symptoms and get an AI-powered prediction!\n\nGo to: Prediction Page → Select Symptoms → Get Results"
    
    # Check for help
    if "help" in msg or "what can you do" in msg:
        return "🤖 I can help you with:\n\n1. **Disease Information** — Ask about any disease (e.g., 'tell me about diabetes')\n2. **Precautions** — Ask for precautions (e.g., 'precautions for flu')\n3. **Healthy Habits** — Type 'healthy habits' for lifestyle tips\n4. **Symptoms** — I'll guide you to our prediction tool\n\nJust type your question!"
    
    # Default response
    return "🤔 I'm not sure I understand. Try asking me:\n• About a specific disease (e.g., 'what is diabetes?')\n• For precautions (e.g., 'precautions for malaria')\n• For healthy habits\n• Type 'help' for all options"

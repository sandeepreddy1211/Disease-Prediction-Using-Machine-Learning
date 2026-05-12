"""
===========================================================
FILE: train_model.py
===========================================================
PURPOSE:
    Train a Decision Tree Classifier on disease-symptom data.
    Save the trained model using pickle for use in the web app.
    Generate evaluation metrics and visualizations.

WHY DECISION TREE?
    1. Easy to understand and visualize
    2. No feature scaling required
    3. Handles both numerical and categorical data
    4. Great for classification tasks
    5. Easy to explain in interviews

DATA FLOW:
    CSV Dataset → Load with Pandas → Split into Train/Test
    → Train Decision Tree → Save Model → Generate Metrics
===========================================================
"""

# ===== IMPORT LIBRARIES =====
import pandas as pd                          # For data manipulation
import numpy as np                           # For numerical operations
import pickle                                # For saving/loading model
import os                                    # For file/folder operations
import matplotlib                            # For plotting
matplotlib.use('Agg')                        # Use non-interactive backend
import matplotlib.pyplot as plt              # For creating plots
import seaborn as sns                        # For beautiful visualizations
from sklearn.model_selection import train_test_split  # Split data
from sklearn.tree import DecisionTreeClassifier       # Our ML model
from sklearn.metrics import (                # Evaluation metrics
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
import json                                  # For saving metrics as JSON


def train_and_save_model():
    """
    Main function to train the model and save everything.
    This is called when we run this file directly.
    """
    print("=" * 50)
    print("  Medical Disease Prediction - Model Training")
    print("=" * 50)
    
    # ===== STEP 1: LOAD THE DATASET =====
    print("\n[1/6] Loading dataset...")
    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv("dataset/disease_symptoms.csv")
    print(f"  Dataset shape: {df.shape}")
    print(f"  Number of diseases: {df['Disease'].nunique()}")
    print(f"  Diseases: {', '.join(df['Disease'].unique())}")
    
    # ===== STEP 2: PREPARE FEATURES AND LABELS =====
    print("\n[2/6] Preparing features and labels...")
    # X = all columns except 'Disease' (these are our symptoms/features)
    X = df.drop("Disease", axis=1)
    # y = the 'Disease' column (this is what we want to predict)
    y = df["Disease"]
    
    # Get list of symptom names (feature names)
    symptom_list = list(X.columns)
    print(f"  Number of features (symptoms): {len(symptom_list)}")
    print(f"  Symptoms: {', '.join(symptom_list)}")
    
    # ===== STEP 3: SPLIT INTO TRAIN AND TEST SETS =====
    print("\n[3/6] Splitting data into train and test sets...")
    # 80% training, 20% testing
    # random_state=42 ensures reproducible results
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"  Training samples: {len(X_train)}")
    print(f"  Testing samples: {len(X_test)}")
    
    # ===== STEP 4: TRAIN THE MODEL =====
    print("\n[4/6] Training Decision Tree Classifier...")
    # Create the Decision Tree model
    # max_depth=10 prevents overfitting
    # random_state=42 for reproducibility
    model = DecisionTreeClassifier(
        max_depth=10,
        random_state=42,
        criterion='gini'     # Use Gini impurity for splitting
    )
    
    # Fit (train) the model on training data
    model.fit(X_train, y_train)
    print("  Model trained successfully!")
    
    # ===== STEP 5: EVALUATE THE MODEL =====
    print("\n[5/6] Evaluating model performance...")
    # Make predictions on test data
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    # Use 'weighted' average for multi-class classification
    precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    
    print(f"  Accuracy:  {accuracy * 100:.2f}%")
    print(f"  Precision: {precision * 100:.2f}%")
    print(f"  Recall:    {recall * 100:.2f}%")
    print(f"  F1-Score:  {f1 * 100:.2f}%")
    
    # ===== STEP 6: SAVE EVERYTHING =====
    print("\n[6/6] Saving model and artifacts...")
    
    # Create directories if they don't exist
    os.makedirs("model", exist_ok=True)
    os.makedirs("static/images", exist_ok=True)
    
    # Save the trained model using pickle
    with open("model/disease_model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("  Model saved to: model/disease_model.pkl")
    
    # Save the symptom list (needed for prediction)
    with open("model/symptom_list.pkl", "wb") as f:
        pickle.dump(symptom_list, f)
    print("  Symptom list saved to: model/symptom_list.pkl")
    
    # Save evaluation metrics as JSON
    metrics = {
        "accuracy": round(accuracy * 100, 2),
        "precision": round(precision * 100, 2),
        "recall": round(recall * 100, 2),
        "f1_score": round(f1 * 100, 2)
    }
    with open("model/metrics.json", "w") as f:
        json.dump(metrics, f, indent=4)
    print("  Metrics saved to: model/metrics.json")
    
    # ===== GENERATE CONFUSION MATRIX HEATMAP =====
    print("\n  Generating Confusion Matrix heatmap...")
    # Get unique labels that appear in predictions
    labels = sorted(list(set(list(y_test) + list(y_pred))))
    cm = confusion_matrix(y_test, y_pred, labels=labels)
    
    plt.figure(figsize=(14, 10))
    sns.heatmap(
        cm, annot=True, fmt='d', cmap='Blues',
        xticklabels=[l.replace('_', ' ') for l in labels],
        yticklabels=[l.replace('_', ' ') for l in labels]
    )
    plt.title("Confusion Matrix - Disease Prediction Model", fontsize=14, fontweight='bold')
    plt.xlabel("Predicted Disease", fontsize=12)
    plt.ylabel("Actual Disease", fontsize=12)
    plt.xticks(rotation=45, ha='right', fontsize=8)
    plt.yticks(fontsize=8)
    plt.tight_layout()
    plt.savefig("static/images/confusion_matrix.png", dpi=150, bbox_inches='tight')
    plt.close()
    print("  Confusion Matrix saved to: static/images/confusion_matrix.png")
    
    # ===== GENERATE FEATURE IMPORTANCE GRAPH =====
    print("  Generating Feature Importance graph...")
    # Get feature importances from the trained model
    importances = model.feature_importances_
    
    # Create a DataFrame for easy plotting
    feat_imp_df = pd.DataFrame({
        'Symptom': [s.replace('_', ' ') for s in symptom_list],
        'Importance': importances
    }).sort_values('Importance', ascending=True)
    
    plt.figure(figsize=(10, 8))
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(feat_imp_df)))
    plt.barh(feat_imp_df['Symptom'], feat_imp_df['Importance'], color=colors)
    plt.title("Feature Importance - Which Symptoms Matter Most?", fontsize=14, fontweight='bold')
    plt.xlabel("Importance Score", fontsize=12)
    plt.ylabel("Symptoms", fontsize=12)
    plt.tight_layout()
    plt.savefig("static/images/feature_importance.png", dpi=150, bbox_inches='tight')
    plt.close()
    print("  Feature Importance saved to: static/images/feature_importance.png")
    
    # ===== PRINT SUMMARY =====
    print("\n" + "=" * 50)
    print("  Training Complete! All files saved.")
    print("=" * 50)
    print("\nYou can now run the web app with: python app.py")
    
    return model, metrics


# Run training when this file is executed directly
if __name__ == "__main__":
    train_and_save_model()

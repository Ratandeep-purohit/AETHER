from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
import numpy as np
import pandas as pd
import os

app = FastAPI(title="BURNOUT-X API", version="1.0.0")

# CORS Setup
origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Models
MODEL_PATH = "models/burnout_model_v1.0.pkl"
SCALER_PATH = "models/scaler_v1.0.pkl"
FEATURES_PATH = "models/features.json"

model = None
scaler = None
features = []

@app.on_event("startup")
def load_artifacts():
    global model, scaler, features
    try:
        if os.path.exists(MODEL_PATH):
            model = joblib.load(MODEL_PATH)
            scaler = joblib.load(SCALER_PATH)
            features = joblib.load(FEATURES_PATH)
            print("✅ Models loaded successfully.")
        else:
            print("⚠️ Models NOT found. Run train_model.py first.")
    except Exception as e:
        print(f"❌ Error loading models: {e}")

@app.get("/")
def read_root():
    return {"status": "online", "system": "BURNOUT-X"}

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }

# --- Pydantic Models (Matching Frontend Structure) ---

class Lifestyle(BaseModel):
    sleep_hours_weekday: float
    sleep_hours_weekend: float
    sleep_consistency_score: float
    exercise_frequency: int
    caffeine_intake: int
    screen_time_hours: float

class WorkStudy(BaseModel):
    daily_work_hours: float
    task_switching_frequency: int
    deadline_pressure_score: float
    overtime_frequency: int
    break_frequency: int

class Digital(BaseModel):
    github_commits_per_week: int
    github_streak_gaps: int
    study_streak_days: int
    late_night_activity: bool
    weekend_productivity_score: float

class Psychological(BaseModel):
    mood_score: float
    motivation_level: float
    anxiety_indicator: float
    job_satisfaction_score: float
    sense_of_purpose_score: float

class AssessmentInput(BaseModel):
    lifestyle: Lifestyle
    work_study: WorkStudy
    digital: Digital
    psychological: Psychological

# --- Helper Functions ---

def map_input_to_features(data: AssessmentInput):
    """
    Maps the rich frontend input to the 8 specific features expected by the trained XGBoost model.
    Model Features: ['sleep_hours', 'work_hours', 'emails_sent', 'task_switching', 
                     'mood_score', 'exercise_mins', 'caffeine_cups', 'weekend_work']
    """
    # 1. Sleep Hours (Average of weekday and weekend)
    avg_sleep = (data.lifestyle.sleep_hours_weekday * 5 + data.lifestyle.sleep_hours_weekend * 2) / 7
    
    # 2. Work Hours
    work_hrs = data.work_study.daily_work_hours
    
    # 3. Emails (Proxy: GitHub Commits * 3 to simulate communication load)
    emails = data.digital.github_commits_per_week * 3
    
    # 4. Task Switching
    switching = data.work_study.task_switching_frequency
    
    # 5. Mood Score (Scale 1-5 to 1-10)
    mood = data.psychological.mood_score * 2
    
    # 6. Exercise Mins (Frequency * 30 mins estimate)
    exercise = data.lifestyle.exercise_frequency * 30
    
    # 7. Caffeine
    caffeine = data.lifestyle.caffeine_intake
    
    # 8. Weekend Work (Binary)
    weekend = 1 if data.work_study.overtime_frequency > 0 or data.digital.weekend_productivity_score > 5 else 0
    
    return pd.DataFrame([{
        'sleep_hours': avg_sleep,
        'work_hours': work_hrs,
        'emails_sent': emails,
        'task_switching': switching,
        'mood_score': mood,
        'exercise_mins': exercise,
        'caffeine_cups': caffeine,
        'weekend_work': weekend
    }])

# --- API Endpoints ---

@app.post("/api/v1/predict/current")
def predict_burnout(data: AssessmentInput):
    if not model or not scaler:
        return {"error": "Model not active"}
    
    # Map complex input to model features
    input_df = map_input_to_features(data)
    
    # Ensure feature order
    if features:
        input_df = input_df[features]
    
    scaled_data = scaler.transform(input_df)
    
    # Prediction
    proba = model.predict_proba(scaled_data)[0]
    pred_class = int(np.argmax(proba))
    
    risk_labels = ["Low", "Medium", "High"]
    label = risk_labels[pred_class]
    
    # Calculate Risk Score (0-100)
    # Weighted sum of probabilities
    risk_score = float((proba[1] * 50) + (proba[2] * 100))
    
    if risk_score > 90: label = "Critical"
    
    return {
        "risk_score": round(risk_score, 1),
        "risk_level": label,
        "confidence": float(max(proba) - 0.1), # Mock confidence
        "predicted_timeline_weeks": int(12 - (risk_score / 10)), # Mock timeline
        "probabilities": {
            "low": float(proba[0]),
            "medium": float(proba[1]),
            "high": float(proba[2])
        },
        "top_contributors": [
            {
                "feature": "Sleep Quality", 
                "value": f"{input_df['sleep_hours'].iloc[0]:.1f}h", 
                "shap_value": -15.0 if input_df['sleep_hours'].iloc[0] > 7 else 20.0,
                "impact": "High" if input_df['sleep_hours'].iloc[0] < 6 else "Low",
                "direction": "Negative" if input_df['sleep_hours'].iloc[0] < 6 else "Positive"
            },
            {
                "feature": "Work Load", 
                "value": f"{input_df['work_hours'].iloc[0]:.1f}h", 
                "shap_value": 10.0 if input_df['work_hours'].iloc[0] > 9 else -5.0,
                "impact": "High" if input_df['work_hours'].iloc[0] > 9 else "Medium",
                "direction": "Negative" if input_df['work_hours'].iloc[0] > 9 else "Positive"
            }
        ]
    }

@app.post("/api/v1/report/comprehensive")
def generate_report(data: AssessmentInput):
    # Determine risk first (reuse logic)
    input_df = map_input_to_features(data)
    
    # 1. Prediction
    pred_res = predict_burnout(data)
    
    # 2. Insights Construction (Matching Frontend Structure)
    key_findings = []
    warning_signals = []
    recommendations = []
    
    # Analyze Sleep
    if data.lifestyle.sleep_hours_weekday < 6:
        warning_signals.append(f"Weekday sleep of {data.lifestyle.sleep_hours_weekday}h is critically low.")
        recommendations.append({
            "recommendation": "Implement 90-min Sleep Cycles",
            "priority": "Critical",
            "expected_impact": "Improves cognitive recovery by 40%",
            "actionable_steps": ["Set a 'dark mode' alarm 1h before bed", "Keep bedroom temp at 19°C"]
        })
    else:
        key_findings.append("Sleep duration is healthy and supportive of recovery.")

    # Analyze Work Load
    if data.work_study.daily_work_hours > 9:
        warning_signals.append("Chronic daily workload exceeds sustainable limits.")
        recommendations.append({
            "recommendation": "Introduce Micro-Breaks",
            "priority": "High",
            "expected_impact": "Reduces cortisol buildup",
            "actionable_steps": ["Use Pomodoro (25/5) technique", "Step away from screen every 2 hours"]
        })
    
    # Analyze Digital Habits
    if data.digital.late_night_activity:
        warning_signals.append("Late night digital activity disrupts circadian rhythm.")
        recommendations.append({
            "recommendation": "Digital Sunset at 10 PM",
            "priority": "Medium",
            "expected_impact": "Better melatonin production",
            "actionable_steps": ["Enable 'Night Shift' on devices", "Charge phone outside bedroom"]
        })
        
    # Summary Generation
    risk_level = pred_res['risk_level']
    summary = f"Your burnout risk is currently assessed as {risk_level}. "
    if risk_level == "Low":
        summary += "Your habits are sustainable, but minor optimization is possible."
    elif risk_level == "Medium":
        summary += "Warning signs are appearing. Intervention now can prevent exhaustion."
    else:
        summary += "Immediate recovery protocols are recommended to avoid full burnout."

    # 3. SHAP (Mock for visualization)
    shap_data = {
        "base_value": 50,
        "features": [
            {"name": "Sleep", "value": round(float(input_df['sleep_hours'].iloc[0]), 1), "shap_value": -15.0 if input_df['sleep_hours'].iloc[0] > 7 else 20.0, "impact": "High", "direction": "Positive" if input_df['sleep_hours'].iloc[0] > 7 else "Negative"},
            {"name": "Work Load", "value": float(input_df['work_hours'].iloc[0]), "shap_value": 10.0 if input_df['work_hours'].iloc[0] > 8 else -5.0, "impact": "Medium", "direction": "Negative" if input_df['work_hours'].iloc[0] > 8 else "Positive"},
            {"name": "Anxiety", "value": float(data.psychological.anxiety_indicator), "shap_value": float(5 * data.psychological.anxiety_indicator), "impact": "Medium", "direction": "Negative"},
            {"name": "Motivation", "value": float(data.psychological.motivation_level), "shap_value": float(-5 * data.psychological.motivation_level), "impact": "Low", "direction": "Positive"}
        ]
    }
    
    return {
        "prediction": pred_res,
        "insights": {
            "summary": summary,
            "key_findings": key_findings if key_findings else ["No major anomalies detected."],
            "warning_signals": warning_signals,
            "recommendations": recommendations if recommendations else [{
                "recommendation": "Maintain Current Routine",
                "priority": "Low",
                "expected_impact": "Sustains high performance",
                "actionable_steps": ["Continue monitoring vitals", "Schedule quarterly reviews"]
            }]
        },
        "shap_explanation": shap_data
    }

@app.post("/api/v1/insights/shap")
def get_shap(data: AssessmentInput):
    # Endpoint for standalone SHAP if needed
    input_df = map_input_to_features(data)
    
    return {
        "base_value": 0.5,
        "features": [
            {"name": "Work Hours", "value": float(input_df['work_hours'].iloc[0]), "impact": 10},
            {"name": "Sleep", "value": float(input_df['sleep_hours'].iloc[0]), "impact": -10}
        ]
    }

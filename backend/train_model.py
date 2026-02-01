import pandas as pd
import numpy as np
import xgboost as xgb
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import accuracy_score, classification_report

# Ensure models directory exists
os.makedirs("models", exist_ok=True)

print("🚀 Starting synthetic data generation...")

# 1. Generate Synthetic Data
np.random.seed(42)
n_samples = 1000

data = {
    'sleep_hours': np.random.normal(7, 1.5, n_samples),
    'work_hours': np.random.normal(9, 2, n_samples),
    'emails_sent': np.random.poisson(20, n_samples),
    'task_switching': np.random.randint(5, 50, n_samples),
    'mood_score': np.random.randint(1, 10, n_samples),
    'exercise_mins': np.random.exponential(30, n_samples),
    'caffeine_cups': np.random.poisson(2, n_samples),
    'weekend_work': np.random.choice([0, 1], n_samples, p=[0.7, 0.3])
}

df = pd.DataFrame(data)

# Logic for Ground Truth (approximate burnout)
# High risk if: High work + Low sleep + High mood variability (simulated by inverse mood)
burden = (df['work_hours'] * 1.2) + (df['task_switching'] * 0.5) + (df['weekend_work'] * 5)
recovery = (df['sleep_hours'] * 2) + (df['exercise_mins'] * 0.1) + (df['mood_score'] * 1.5)

risk_score = burden - recovery
# Normalize risk score to 0-100 logic roughly
# Label: 0=Low, 1=Medium, 2=High
threshold_low = risk_score.quantile(0.33)
threshold_high = risk_score.quantile(0.66)

def classify(x):
    if x < threshold_low: return 0 # Low
    if x < threshold_high: return 1 # Medium
    return 2 # High

df['burnout_level'] = risk_score.apply(classify)

print(f"📊 Dataset shape: {df.shape}")
print(df['burnout_level'].value_counts())

# 2. Preprocessing
X = df.drop('burnout_level', axis=1)
y = df['burnout_level']

scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# 3. Train Model
print("🧠 Training XGBoost model...")
model = xgb.XGBClassifier(
    objective='multi:softprob',
    num_class=3,
    eval_metric='mlogloss',
    use_label_encoder=False
)
model.fit(X_train, y_train)

# 4. Evaluate
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"✅ Model Accuracy: {acc:.2f}")
print("Classification Report:")
print(classification_report(y_test, preds))

# 5. Save Artifacts
print("💾 Saving model and scaler...")
joblib.dump(model, "models/burnout_model_v1.0.pkl")
joblib.dump(scaler, "models/scaler_v1.0.pkl")
joblib.dump(list(X.columns), "models/features.json")

print("🎉 DONE! Model is ready for the API.")

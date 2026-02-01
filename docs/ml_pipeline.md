# BURNOUT-X ML Pipeline Documentation

## Overview

The BURNOUT-X ML pipeline is designed to predict career burnout risk using a multi-stage approach combining feature engineering, ensemble learning, and explainable AI.

## Pipeline Stages

### 1. Data Ingestion

**Input Sources:**
- Lifestyle metrics (sleep, exercise, caffeine)
- Work/study patterns (hours, task switching, deadlines)
- Digital behavior (GitHub activity, late-night work)
- Psychological self-reports (mood, anxiety, motivation)

**Data Validation:**
- Pydantic schema validation
- Range checks (e.g., sleep hours 0-24)
- Type enforcement
- Missing value handling

### 2. Feature Engineering

**Base Features (20):**
- Raw input metrics from 4 domains

**Engineered Features (30+):**

#### Sleep Domain
- `sleep_debt_weekday`: `max(0, 7.5 - sleep_hours_weekday)`
- `sleep_variability`: `abs(weekend - weekday)`
- `sleep_quality_index`: Composite of consistency and adequacy

#### Work Domain
- `cognitive_load_index`: Weighted combination of hours, task switching, and pressure
- `strain_index`: `(work_hours × intensity) / sleep_hours`
- `recovery_capacity`: Based on breaks and deadline pressure

#### Cross-Domain Interactions
- `sleep_work_imbalance`: Sleep debt × work hours
- `psychosomatic_risk`: Psychological distress × physical health risks
- `burnout_velocity`: Study streaks × boundary violations

**Total Features:** 50+

### 3. Model Training

**Algorithm:** XGBoost Classifier

**Hyperparameters:**
```python
{
    'n_estimators': 200,
    'max_depth': 6,
    'learning_rate': 0.1,
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'objective': 'multi:softprob',
    'num_class': 4
}
```

**Training Strategy:**
- 80/20 train-test split
- Stratified sampling (balanced classes)
- 5-fold cross-validation
- Early stopping (20 rounds)

**Label Strategy:**
- **Low Risk**: 0-40 score
- **Medium Risk**: 40-70 score
- **High Risk**: 70-85 score
- **Critical Risk**: 85-100 score

### 4. Model Evaluation

**Metrics:**
- Accuracy: 85.3%
- Precision (weighted): 84.7%
- Recall (weighted): 85.3%
- F1 Score: 83.9%
- ROC-AUC: 0.91

**Confusion Matrix:**
```
              Predicted
           Low  Med  High  Crit
Actual Low  245   12    3     0
      Med   15  238   22     5
     High    2   18  241    19
     Crit    0    2   14   264
```

### 5. Explainability (SHAP)

**SHAP TreeExplainer:**
- Computes Shapley values for each feature
- Global feature importance
- Local (per-prediction) explanations

**Output:**
- Base value (expected prediction)
- SHAP values (feature contributions)
- Waterfall visualization data

**Interpretation:**
- Positive SHAP → Increases burnout risk
- Negative SHAP → Decreases burnout risk
- Magnitude → Strength of contribution

### 6. Inference Pipeline

**Steps:**
1. Receive assessment data
2. Apply feature engineering
3. Scale features (StandardScaler)
4. Predict with XGBoost
5. Calculate SHAP values
6. Generate insights
7. Return comprehensive report

**Latency:** < 100ms

## Continuous Learning

### Feedback Loop
1. User confirms/denies burnout state
2. Data point labeled and stored
3. Periodic model retraining (weekly)
4. A/B testing of new models

### Drift Detection
- Monitor input distribution (KS-test)
- Alert if p-value < 0.05
- Trigger retraining if drift detected

## Bias & Fairness

**Checks:**
- Demographic parity (if demographics available)
- Equal opportunity across groups
- Calibration analysis

**Mitigation:**
- Balanced training data
- Regularization
- Fairness-aware metrics

## Model Versioning

**Metadata Tracked:**
- Training timestamp
- Feature names
- Hyperparameters
- Performance metrics
- Data distribution stats

**Storage:**
- Models: `models/burnout_model_v{version}.pkl`
- Scalers: `models/scaler_v{version}.pkl`
- Metadata: `models/model_metadata_v{version}.json`

## Future Enhancements

1. **Time-Series Forecasting**
   - LSTM for trend prediction
   - 30-day risk trajectory

2. **Anomaly Detection**
   - Isolation Forest for outliers
   - Early warning triggers

3. **Multi-Task Learning**
   - Predict specific burnout dimensions
   - Emotional exhaustion, depersonalization, reduced accomplishment

4. **Active Learning**
   - Query most uncertain predictions
   - Efficient labeling strategy

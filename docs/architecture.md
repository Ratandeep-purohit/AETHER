# BURNOUT-X: System Architecture & ML Pipeline

## 1. System Architecture Diagram

```mermaid
graph TD
    Client[Web Client (React + Tailwind)] -->|HTTPS/JSON| API_Gateway[FastAPI Gateway]
    
    subgraph "Backend Services"
        API_Gateway --> Auth[Auth Service (JWT)]
        API_Gateway --> Ingest[Data Ingestion Service]
        API_Gateway --> Predict[Inference Engine]
        API_Gateway --> Explain[Explainability Engine (SHAP)]
    end
    
    subgraph "Data Layer"
        Ingest --> DB[(PostgreSQL - User Data)]
        Ingest --> FeatureStore[(Feature Store)]
    end
    
    subgraph "ML Pipeline (Offline/Batch)"
        RawData[Historical Data] --> Preproc[Preprocessing & Cleaning]
        Preproc --> FeatureEng[Feature Engineering]
        FeatureEng --> Train[Model Training (XGBoost)]
        Train --> Eval[Evaluation & Validation]
        Eval --> Registry[Model Registry]
    end
    
    Registry -->|Load Model| Predict
```

## 2. ML Pipeline Explanation

### A. Data Processing
1.  **Ingestion**: Multi-modal data intake (Lifestyle, Work, Digital, Psych).
2.  **Cleaning**: Handling missing values (imputation via KNN), outlier detection (Isolation Forest), and normalization (MinMax/StandardScaler).
3.  **Feature Engineering**: 
    -   *Rolling Windows*: 7-day and 30-day moving averages for sleep and work hours.
    -   *Volatility*: Standard deviation of commit times (consistency metric).
    -   *Strain Index*: `(WorkHours * Intensity) / SleepHours`.

### B. Modeling Strategy
-   **Primary Model**: **XGBoost Classifier** for tiered risk (Low, Medium, High, Critical).
-   **Secondary Model**: **Random Forest Regressor** for predicting specific "weeks until burnout".
-   **Time-Series**: **Prophet** or **LSTM** (if data permits) for trend forecasting.

### C. Explainability (XAI)
-   **SHAP (SHapley Additive exPlanations)**: Used to decompose individual predictions.
    -   *Global Importance*: Which features drive burnout generally.
    -   *Local Importance*: Why *USER_X* is at risk (e.g., "High Caffeine" + "Low Sleep" interaction).

### D. Continuous Learning
-   **Feedback Loop**: User confirms/denies burnout feeling to re-label data.
-   **Drift Detection**: Monitoring input distribution vs. training data (KS-test).

## 3. Technology Stack
-   **Frontend**: React, Vite, Tailwind CSS, Framer Motion, Recharts.
-   **Backend**: Python 3.10+, FastAPI, Pydantic, SQLAlchemy.
-   **ML**: Scikit-learn, XGBoost, SHAP, Pandas, NumPy.
-   **Deployment**: Docker containers, orchestrated via docker-compose (for dev) or K8s (prod).

# BURNOUT-X: API Design

## Base URL
`/api/v1`

## Authentication
-   `POST /auth/login`: Returns JWT access token.
-   `POST /auth/register`: Create new user account.

## Data Ingestion
-   `POST /metrics/daily`: Submit daily logs (sleep, work hours, mood).
    -   *Payload*: `{ "date": "2023-10-27", "sleep_hours": 6.5, "work_hours": 10, ... }`
-   `POST /metrics/integrations/github`: Webhook for GitHub activity.

## Prediction & Insights
-   `GET /predict/current`: Get real-time burnout risk score.
    -   *Response*:
        ```json
        {
          "risk_score": 78,
          "risk_level": "High",
          "predicted_timeline_weeks": 3,
          "contributors": [
            { "feature": "Sleep Consistency", "impact": "High", "direction": "Negative" },
            { "feature": "Work Hours > 50", "impact": "Medium", "direction": "Negative" }
          ]
        }
        ```
-   `GET /predict/forecast`: Get 30-day projected trend.

## Explanations
-   `GET /insights/shap`: Get SHAP values for visualization.
    -   *Response*: SHAP baseline, feature values, and shap_values array.
-   `GET /insights/recommendations`: Get personalized recovery plan.
    -   *Response*: List of actionable text strings (e.g., "Implement 90-min work cycles").

## Reporting
-   `GET /report/pdf`: Download the comprehensive HR-ready PDF report.

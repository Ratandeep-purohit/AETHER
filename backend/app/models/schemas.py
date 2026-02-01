"""
BURNOUT-X Data Schemas
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime, date
from enum import Enum


class RiskLevel(str, Enum):
    """Burnout risk categories"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class ImpactDirection(str, Enum):
    """Feature impact direction"""
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"


# ============ Input Schemas ============

class LifestyleSignals(BaseModel):
    """Lifestyle & Health metrics"""
    sleep_hours_weekday: float = Field(..., ge=0, le=24, description="Average weekday sleep hours")
    sleep_hours_weekend: float = Field(..., ge=0, le=24, description="Average weekend sleep hours")
    sleep_consistency_score: float = Field(..., ge=0, le=10, description="Sleep regularity (0-10)")
    exercise_frequency: int = Field(..., ge=0, le=7, description="Exercise sessions per week")
    caffeine_intake: int = Field(..., ge=0, le=20, description="Caffeinated drinks per day")
    screen_time_hours: float = Field(..., ge=0, le=24, description="Daily screen time")


class WorkStudySignals(BaseModel):
    """Work/Study productivity metrics"""
    daily_work_hours: float = Field(..., ge=0, le=24, description="Average daily work hours")
    task_switching_frequency: int = Field(..., ge=0, le=100, description="Context switches per day")
    deadline_pressure_score: float = Field(..., ge=0, le=10, description="Deadline stress level (0-10)")
    overtime_frequency: int = Field(..., ge=0, le=7, description="Overtime days per week")
    break_frequency: int = Field(..., ge=0, le=20, description="Breaks taken per day")


class DigitalBehavior(BaseModel):
    """Digital activity patterns"""
    github_commits_per_week: int = Field(..., ge=0, description="Weekly GitHub commits")
    github_streak_gaps: int = Field(..., ge=0, description="Days since last commit")
    study_streak_days: int = Field(..., ge=0, description="Consecutive study days")
    late_night_activity: bool = Field(..., description="Activity after midnight")
    weekend_productivity_score: float = Field(..., ge=0, le=10, description="Weekend work intensity (0-10)")


class PsychologicalSignals(BaseModel):
    """Psychological & emotional metrics"""
    mood_score: float = Field(..., ge=1, le=5, description="Self-reported mood (1-5 Likert)")
    motivation_level: float = Field(..., ge=1, le=5, description="Motivation level (1-5)")
    anxiety_indicator: float = Field(..., ge=1, le=5, description="Anxiety level (1-5)")
    job_satisfaction_score: float = Field(..., ge=1, le=5, description="Job satisfaction (1-5)")
    sense_of_purpose_score: float = Field(..., ge=1, le=5, description="Purpose/meaning (1-5)")


class BurnoutAssessmentInput(BaseModel):
    """Complete burnout assessment input"""
    user_id: Optional[str] = None
    timestamp: Optional[datetime] = None
    lifestyle: LifestyleSignals
    work_study: WorkStudySignals
    digital: DigitalBehavior
    psychological: PsychologicalSignals
    
    class Config:
        json_schema_extra = {
            "example": {
                "lifestyle": {
                    "sleep_hours_weekday": 6.5,
                    "sleep_hours_weekend": 8.0,
                    "sleep_consistency_score": 4.5,
                    "exercise_frequency": 2,
                    "caffeine_intake": 4,
                    "screen_time_hours": 12.0
                },
                "work_study": {
                    "daily_work_hours": 10.5,
                    "task_switching_frequency": 45,
                    "deadline_pressure_score": 8.5,
                    "overtime_frequency": 5,
                    "break_frequency": 3
                },
                "digital": {
                    "github_commits_per_week": 25,
                    "github_streak_gaps": 0,
                    "study_streak_days": 14,
                    "late_night_activity": True,
                    "weekend_productivity_score": 7.5
                },
                "psychological": {
                    "mood_score": 2.5,
                    "motivation_level": 2.0,
                    "anxiety_indicator": 4.5,
                    "job_satisfaction_score": 2.5,
                    "sense_of_purpose_score": 3.0
                }
            }
        }


# ============ Output Schemas ============

class FeatureContribution(BaseModel):
    """Individual feature contribution to burnout risk"""
    feature: str
    value: float
    shap_value: float
    impact: str  # "High", "Medium", "Low"
    direction: ImpactDirection


class BurnoutPrediction(BaseModel):
    """Primary prediction output"""
    risk_score: float = Field(..., ge=0, le=100, description="Burnout risk score (0-100)")
    risk_level: RiskLevel
    confidence: float = Field(..., ge=0, le=1, description="Model confidence")
    predicted_timeline_weeks: Optional[int] = Field(None, description="Estimated weeks until burnout")
    
    # Top contributors
    top_contributors: List[FeatureContribution]
    
    # Metadata
    prediction_timestamp: datetime
    model_version: str


class InsightRecommendation(BaseModel):
    """Personalized actionable recommendation"""
    category: str  # "Sleep", "Work", "Mental Health", etc.
    priority: str  # "Critical", "High", "Medium", "Low"
    recommendation: str
    expected_impact: str
    actionable_steps: List[str]


class AIInsights(BaseModel):
    """AI-generated insights and explanations"""
    summary: str  # Human-readable explanation
    key_findings: List[str]
    recommendations: List[InsightRecommendation]
    warning_signals: List[str]


class TrendDataPoint(BaseModel):
    """Historical trend data point"""
    date: date
    risk_score: float
    confidence_lower: float
    confidence_upper: float


class BurnoutForecast(BaseModel):
    """30-day forecast projection"""
    current_risk: float
    projected_trend: str  # "Improving", "Stable", "Declining", "Critical"
    forecast_data: List[TrendDataPoint]


class SHAPExplanation(BaseModel):
    """SHAP explainability data"""
    base_value: float
    feature_names: List[str]
    feature_values: List[float]
    shap_values: List[float]
    
    # For waterfall chart
    expected_value: float
    prediction_value: float


class ComprehensiveReport(BaseModel):
    """Complete burnout assessment report"""
    prediction: BurnoutPrediction
    insights: AIInsights
    shap_explanation: SHAPExplanation
    forecast: Optional[BurnoutForecast] = None
    generated_at: datetime


# ============ User Management ============

class UserCreate(BaseModel):
    """User registration"""
    email: str
    username: str
    password: str
    full_name: Optional[str] = None


class UserLogin(BaseModel):
    """User login"""
    username: str
    password: str


class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Token payload"""
    username: Optional[str] = None
    user_id: Optional[int] = None

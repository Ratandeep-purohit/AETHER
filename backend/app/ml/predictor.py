"""
BURNOUT-X Prediction Engine
Real-time inference with SHAP explainability
"""
import numpy as np
import pandas as pd
import joblib
import shap
from pathlib import Path
from typing import Dict, Any, List, Tuple
from loguru import logger

from app.models.schemas import (
    BurnoutAssessmentInput,
    BurnoutPrediction,
    FeatureContribution,
    RiskLevel,
    ImpactDirection,
    SHAPExplanation,
    AIInsights,
    InsightRecommendation
)
from app.ml.feature_engineering import FeatureEngineer
from datetime import datetime


class BurnoutPredictor:
    """
    Production inference engine with SHAP explainability
    """
    
    def __init__(self, model_path: str, scaler_path: str):
        """
        Initialize predictor with trained model
        
        Args:
            model_path: Path to trained XGBoost model
            scaler_path: Path to fitted scaler
        """
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        self.feature_engineer = FeatureEngineer()
        
        # Load metadata to get feature names and order
        self.feature_names = None
        metadata_path = Path(model_path).parent / f"model_metadata_{Path(model_path).stem.split('_')[-1]}.json"
        
        # Try a more robust way to find metadata
        if not metadata_path.exists():
            # Fallback to looking for any .json file in the directory
            json_files = list(Path(model_path).parent.glob("*.json"))
            if json_files:
                metadata_path = json_files[0]
        
        if metadata_path.exists():
            import json
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
                self.feature_names = metadata.get('feature_names')
                logger.info(f"Loaded {len(self.feature_names)} feature names from metdata")
        
        # Initialize SHAP explainer
        self.explainer = shap.TreeExplainer(self.model)
        
        # Risk thresholds
        self.risk_thresholds = {
            'low': 40,
            'medium': 70,
            'high': 85
        }
        
        logger.info("BurnoutPredictor initialized successfully")
    
    def predict(self, assessment: BurnoutAssessmentInput) -> BurnoutPrediction:
        """
        Generate burnout prediction with explainability
        
        Args:
            assessment: User assessment input
        
        Returns:
            Complete prediction with SHAP contributions
        """
        # Feature engineering
        features_dict = self.feature_engineer.transform(assessment)
        
        # Ensure correct column order
        if self.feature_names:
            ordered_features = [features_dict.get(name, 0.0) for name in self.feature_names]
            feature_df = pd.DataFrame([ordered_features], columns=self.feature_names)
        else:
            feature_df = pd.DataFrame([features_dict])
            self.feature_names = feature_df.columns.tolist()
        
        # Scale features
        features_scaled = self.scaler.transform(feature_df)
        
        # Predict
        prediction_proba = self.model.predict_proba(features_scaled)[0]
        predicted_class = int(self.model.predict(features_scaled)[0])
        
        # Calculate risk score (0-100)
        risk_score = self._calculate_risk_score(prediction_proba)
        risk_level = self._get_risk_level(risk_score)
        
        # Get SHAP values
        shap_values = self.explainer.shap_values(features_scaled)
        
        # Extract top contributors
        top_contributors = self._get_top_contributors(
            features_dict, shap_values, predicted_class
        )
        
        # Estimate timeline
        timeline_weeks = self._estimate_timeline(risk_score, risk_level)
        
        return BurnoutPrediction(
            risk_score=float(risk_score),
            risk_level=risk_level,
            confidence=float(prediction_proba[predicted_class]),
            predicted_timeline_weeks=timeline_weeks,
            top_contributors=top_contributors,
            prediction_timestamp=datetime.now(),
            model_version="v1.0"
        )
    
    def get_shap_explanation(
        self,
        assessment: BurnoutAssessmentInput
    ) -> SHAPExplanation:
        """
        Get detailed SHAP explanation for visualization
        
        Args:
            assessment: User assessment input
        
        Returns:
            SHAP values and metadata for waterfall/force plots
        """
        # Feature engineering
        features_dict = self.feature_engineer.transform(assessment)
        
        # Ensure correct column order
        if self.feature_names:
            ordered_features = [features_dict.get(name, 0.0) for name in self.feature_names]
            feature_df = pd.DataFrame([ordered_features], columns=self.feature_names)
        else:
            feature_df = pd.DataFrame([features_dict])
            self.feature_names = feature_df.columns.tolist()
            
        features_scaled = self.scaler.transform(feature_df)
        
        # Get SHAP values
        shap_values = self.explainer.shap_values(features_scaled)
        predicted_class = int(self.model.predict(features_scaled)[0])
        
        # Get base value (expected value)
        expected_value = self.explainer.expected_value
        if isinstance(expected_value, (np.ndarray, list)):
            if len(expected_value) > predicted_class:
                expected_value = expected_value[predicted_class]
            else:
                expected_value = expected_value[0]
        
        # Get prediction value
        prediction_proba = self.model.predict_proba(features_scaled)[0]
        prediction_value = prediction_proba[predicted_class]
        
        # Extract SHAP values for predicted class
        # shap_values shape can be (samples, classes, features) or (samples, features)
        if len(shap_values.shape) == 3:
            class_shap_values = shap_values[0][predicted_class]
        elif len(shap_values.shape) == 2 and hasattr(self.model, "classes_") and len(self.model.classes_) > 2:
            # For some SHAP versions/models, it might be different
            class_shap_values = shap_values[0]
        else:
            class_shap_values = shap_values[0]
        
        return SHAPExplanation(
            base_value=float(expected_value),
            feature_names=self.feature_names,
            feature_values=[float(features_dict.get(name, 0.0)) for name in self.feature_names],
            shap_values=class_shap_values.tolist(),
            expected_value=float(expected_value),
            prediction_value=float(prediction_value)
        )
    
    def generate_insights(
        self,
        assessment: BurnoutAssessmentInput,
        prediction: BurnoutPrediction
    ) -> AIInsights:
        """
        Generate AI-powered insights and recommendations
        
        Args:
            assessment: User assessment input
            prediction: Burnout prediction
        
        Returns:
            Personalized insights and recommendations
        """
        risk_score = prediction.risk_score
        risk_level = prediction.risk_level
        
        # Generate summary
        summary = self._generate_summary(assessment, prediction)
        
        # Key findings
        key_findings = self._extract_key_findings(prediction)
        
        # Recommendations
        recommendations = self._generate_recommendations(
            assessment, prediction
        )
        
        # Warning signals
        warning_signals = self._identify_warning_signals(assessment, prediction)
        
        return AIInsights(
            summary=summary,
            key_findings=key_findings,
            recommendations=recommendations,
            warning_signals=warning_signals
        )
    
    # ============ Private Helper Methods ============
    
    def _calculate_risk_score(self, proba: np.ndarray) -> float:
        """Convert class probabilities to 0-100 risk score"""
        # Risk scores for each category: Low=10, Medium=55, High=80, Critical=95
        all_class_scores = {
            0: 10,  # Low
            1: 55,  # Medium
            2: 80,  # High
            3: 95   # Critical
        }
        
        # Get actual classes from model
        classes = getattr(self.model, "classes_", [0, 1, 2, 3])
        
        # Calculate weighted average based on available classes
        risk_score = 0
        for i, class_idx in enumerate(classes):
            if i < len(proba):
                score = all_class_scores.get(int(class_idx), 50)
                risk_score += proba[i] * score
        
        return np.clip(risk_score, 0, 100)
    
    def _get_risk_level(self, risk_score: float) -> RiskLevel:
        """Map risk score to category"""
        if risk_score < self.risk_thresholds['low']:
            return RiskLevel.LOW
        elif risk_score < self.risk_thresholds['medium']:
            return RiskLevel.MEDIUM
        elif risk_score < self.risk_thresholds['high']:
            return RiskLevel.HIGH
        else:
            return RiskLevel.CRITICAL
    
    def _get_top_contributors(
        self,
        features_dict: Dict[str, float],
        shap_values: np.ndarray,
        predicted_class: int,
        top_n: int = 5
    ) -> List[FeatureContribution]:
        """Extract top contributing features"""
        
        # Get SHAP values for predicted class
        if len(shap_values.shape) == 3:
            class_shap = shap_values[0][predicted_class]
        elif len(shap_values.shape) == 2 and hasattr(self.model, "classes_") and len(self.model.classes_) > 2:
            class_shap = shap_values[0]
        else:
            class_shap = shap_values[0]
        
        # Get top features by absolute SHAP value
        # Use the order from metadata if available
        feature_names = self.feature_names if self.feature_names else list(features_dict.keys())
        shap_abs = np.abs(class_shap)
        top_indices = np.argsort(shap_abs)[-top_n:][::-1]
        
        contributors = []
        for idx in top_indices:
            if idx >= len(feature_names): continue
            feature_name = feature_names[idx]
            shap_val = float(class_shap[idx])
            feature_val = features_dict.get(feature_name, 0.0)
            
            # Determine impact level
            abs_shap = abs(shap_val)
            if abs_shap > 0.1:
                impact = "High"
            elif abs_shap > 0.05:
                impact = "Medium"
            else:
                impact = "Low"
            
            # Determine direction
            if shap_val > 0:
                direction = ImpactDirection.NEGATIVE  # Increases burnout risk
            elif shap_val < 0:
                direction = ImpactDirection.POSITIVE  # Decreases burnout risk
            else:
                direction = ImpactDirection.NEUTRAL
            
            contributors.append(FeatureContribution(
                feature=self._humanize_feature_name(feature_name),
                value=float(feature_val),
                shap_value=shap_val,
                impact=impact,
                direction=direction
            ))
        
        return contributors
    
    def _estimate_timeline(self, risk_score: float, risk_level: RiskLevel) -> int:
        """Estimate weeks until burnout"""
        if risk_level == RiskLevel.CRITICAL:
            return max(1, int((100 - risk_score) * 0.5))
        elif risk_level == RiskLevel.HIGH:
            return max(2, int((85 - risk_score) * 0.8 + 3))
        elif risk_level == RiskLevel.MEDIUM:
            return max(4, int((70 - risk_score) * 1.2 + 8))
        else:
            return None  # Low risk, no immediate timeline
    
    def _humanize_feature_name(self, feature: str) -> str:
        """Convert feature name to human-readable format"""
        replacements = {
            '_': ' ',
            'score': '',
            'indicator': '',
            'frequency': 'freq.',
            'hours': 'hrs'
        }
        
        name = feature
        for old, new in replacements.items():
            name = name.replace(old, new)
        
        return name.title().strip()
    
    def _generate_summary(
        self,
        assessment: BurnoutAssessmentInput,
        prediction: BurnoutPrediction
    ) -> str:
        """Generate human-readable summary"""
        risk_level = prediction.risk_level.value
        risk_score = prediction.risk_score
        
        # Get top contributor
        top_factor = prediction.top_contributors[0].feature if prediction.top_contributors else "multiple factors"
        
        if prediction.risk_level == RiskLevel.CRITICAL:
            return (
                f"Your burnout risk is CRITICAL ({risk_score:.0f}/100). "
                f"The analysis indicates you are approximately {prediction.predicted_timeline_weeks} weeks "
                f"from severe burnout. Primary driver: {top_factor}. "
                f"Immediate intervention is strongly recommended."
            )
        elif prediction.risk_level == RiskLevel.HIGH:
            return (
                f"Your burnout risk is HIGH ({risk_score:.0f}/100). "
                f"Current trajectory suggests burnout within {prediction.predicted_timeline_weeks} weeks "
                f"if patterns persist. Key contributor: {top_factor}. "
                f"Proactive recovery measures are advised."
            )
        elif prediction.risk_level == RiskLevel.MEDIUM:
            return (
                f"Your burnout risk is MODERATE ({risk_score:.0f}/100). "
                f"While not immediate, sustained patterns could lead to burnout in {prediction.predicted_timeline_weeks} weeks. "
                f"Focus area: {top_factor}. Preventive action recommended."
            )
        else:
            return (
                f"Your burnout risk is LOW ({risk_score:.0f}/100). "
                f"Current work-life balance appears sustainable. "
                f"Continue monitoring {top_factor} to maintain wellbeing."
            )
    
    def _extract_key_findings(self, prediction: BurnoutPrediction) -> List[str]:
        """Extract key findings from prediction"""
        findings = []
        
        for contrib in prediction.top_contributors[:3]:
            if contrib.direction == ImpactDirection.NEGATIVE:
                findings.append(
                    f"{contrib.feature} is significantly elevating your risk (impact: {contrib.impact})"
                )
            elif contrib.direction == ImpactDirection.POSITIVE:
                findings.append(
                    f"{contrib.feature} is providing protective effect (impact: {contrib.impact})"
                )
        
        return findings
    
    def _generate_recommendations(
        self,
        assessment: BurnoutAssessmentInput,
        prediction: BurnoutPrediction
    ) -> List[InsightRecommendation]:
        """Generate personalized recommendations"""
        recommendations = []
        
        # Analyze each domain
        lifestyle = assessment.lifestyle
        work = assessment.work_study
        psych = assessment.psychological
        
        # Sleep recommendations
        if lifestyle.sleep_hours_weekday < 7:
            recommendations.append(InsightRecommendation(
                category="Sleep Optimization",
                priority="Critical" if lifestyle.sleep_hours_weekday < 6 else "High",
                recommendation="Increase weekday sleep to 7-8 hours minimum",
                expected_impact="Could reduce burnout risk by 15-25%",
                actionable_steps=[
                    "Set a consistent bedtime (e.g., 10:30 PM)",
                    "Eliminate screens 1 hour before bed",
                    "Create a wind-down routine (reading, meditation)"
                ]
            ))
        
        # Work-life boundary
        if work.daily_work_hours > 9 or work.overtime_frequency > 3:
            recommendations.append(InsightRecommendation(
                category="Work-Life Boundaries",
                priority="High",
                recommendation="Implement strict work hour limits and recovery periods",
                expected_impact="Could reduce cognitive load by 20-30%",
                actionable_steps=[
                    "Cap work at 8-9 hours daily",
                    "Schedule mandatory 15-min breaks every 90 minutes",
                    "Designate 'no-work' evenings (at least 2 per week)"
                ]
            ))
        
        # Psychological support
        if psych.anxiety_indicator > 3.5 or psych.mood_score < 2.5:
            recommendations.append(InsightRecommendation(
                category="Mental Health",
                priority="Critical",
                recommendation="Seek professional mental health support",
                expected_impact="Essential for sustainable recovery",
                actionable_steps=[
                    "Schedule appointment with therapist/counselor",
                    "Practice daily mindfulness (10-15 minutes)",
                    "Consider cognitive behavioral techniques for anxiety management"
                ]
            ))
        
        # Physical activity
        if lifestyle.exercise_frequency < 2:
            recommendations.append(InsightRecommendation(
                category="Physical Activity",
                priority="Medium",
                recommendation="Increase regular physical activity",
                expected_impact="Could improve mood and energy by 15-20%",
                actionable_steps=[
                    "Start with 20-minute walks 3x per week",
                    "Try stress-reducing activities (yoga, swimming)",
                    "Schedule exercise as non-negotiable calendar blocks"
                ]
            ))
        
        return recommendations[:4]  # Top 4 recommendations
    
    def _identify_warning_signals(
        self,
        assessment: BurnoutAssessmentInput,
        prediction: BurnoutPrediction
    ) -> List[str]:
        """Identify early warning signals"""
        warnings = []
        
        lifestyle = assessment.lifestyle
        work = assessment.work_study
        digital = assessment.digital
        psych = assessment.psychological
        
        if lifestyle.sleep_consistency_score < 5:
            warnings.append("⚠️ Irregular sleep patterns detected - major burnout predictor")
        
        if work.task_switching_frequency > 40:
            warnings.append("⚠️ High context switching - cognitive overload risk")
        
        if digital.late_night_activity and work.daily_work_hours > 9:
            warnings.append("⚠️ Late-night work + long hours - recovery deficit pattern")
        
        if psych.motivation_level < 2.5 and psych.mood_score < 2.5:
            warnings.append("⚠️ Low motivation + low mood - emotional exhaustion indicators")
        
        if lifestyle.caffeine_intake > 4 and lifestyle.sleep_hours_weekday < 6.5:
            warnings.append("⚠️ High caffeine + sleep debt - compensatory behavior pattern")
        
        return warnings

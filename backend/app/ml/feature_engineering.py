"""
BURNOUT-X Feature Engineering
Advanced feature extraction and transformation
"""
import numpy as np
import pandas as pd
from typing import Dict, Any
from app.models.schemas import BurnoutAssessmentInput


class FeatureEngineer:
    """
    Enterprise-grade feature engineering for burnout prediction
    Transforms raw multi-modal signals into ML-ready features
    """
    
    def __init__(self):
        self.feature_names = []
    
    def transform(self, assessment: BurnoutAssessmentInput) -> Dict[str, float]:
        """
        Transform assessment input into engineered features
        
        Returns:
            Dictionary of feature_name: value pairs
        """
        features = {}
        
        # ============ Lifestyle Features ============
        lifestyle = assessment.lifestyle
        
        # Sleep metrics
        features['sleep_hours_weekday'] = lifestyle.sleep_hours_weekday
        features['sleep_hours_weekend'] = lifestyle.sleep_hours_weekend
        features['sleep_consistency_score'] = lifestyle.sleep_consistency_score
        
        # Engineered: Sleep debt
        optimal_sleep = 7.5
        features['sleep_debt_weekday'] = max(0, optimal_sleep - lifestyle.sleep_hours_weekday)
        features['sleep_debt_weekend'] = max(0, optimal_sleep - lifestyle.sleep_hours_weekend)
        features['sleep_variability'] = abs(lifestyle.sleep_hours_weekend - lifestyle.sleep_hours_weekday)
        
        # Engineered: Sleep quality index
        features['sleep_quality_index'] = (
            lifestyle.sleep_consistency_score * 0.4 +
            (1 - features['sleep_debt_weekday'] / 5) * 10 * 0.6
        )
        
        # Health behaviors
        features['exercise_frequency'] = lifestyle.exercise_frequency
        features['caffeine_intake'] = lifestyle.caffeine_intake
        features['screen_time_hours'] = lifestyle.screen_time_hours
        
        # Engineered: Health risk score
        features['caffeine_dependency'] = 1 if lifestyle.caffeine_intake > 3 else 0
        features['sedentary_risk'] = 1 if lifestyle.exercise_frequency < 2 else 0
        features['screen_overload'] = 1 if lifestyle.screen_time_hours > 10 else 0
        
        # ============ Work/Study Features ============
        work = assessment.work_study
        
        features['daily_work_hours'] = work.daily_work_hours
        features['task_switching_frequency'] = work.task_switching_frequency
        features['deadline_pressure_score'] = work.deadline_pressure_score
        features['overtime_frequency'] = work.overtime_frequency
        features['break_frequency'] = work.break_frequency
        
        # Engineered: Cognitive load
        features['cognitive_load_index'] = (
            work.daily_work_hours * 0.3 +
            work.task_switching_frequency / 10 * 0.3 +
            work.deadline_pressure_score * 0.4
        )
        
        # Engineered: Work-life balance
        features['overwork_indicator'] = 1 if work.daily_work_hours > 9 else 0
        features['chronic_overtime'] = 1 if work.overtime_frequency > 3 else 0
        
        # Engineered: Recovery capacity
        features['recovery_capacity'] = (
            work.break_frequency * 0.5 +
            (10 - work.deadline_pressure_score) * 0.5
        )
        
        # Engineered: Strain index (critical metric)
        sleep_avg = (lifestyle.sleep_hours_weekday * 5 + lifestyle.sleep_hours_weekend * 2) / 7
        features['strain_index'] = (
            work.daily_work_hours * (1 + work.deadline_pressure_score / 10)
        ) / max(sleep_avg, 4)  # Prevent division by zero
        
        # ============ Digital Behavior Features ============
        digital = assessment.digital
        
        features['github_commits_per_week'] = digital.github_commits_per_week
        features['github_streak_gaps'] = digital.github_streak_gaps
        features['study_streak_days'] = digital.study_streak_days
        features['late_night_activity'] = 1 if digital.late_night_activity else 0
        features['weekend_productivity_score'] = digital.weekend_productivity_score
        
        # Engineered: Digital behavior patterns
        features['commit_intensity'] = min(digital.github_commits_per_week / 20, 2.0)  # Normalized
        features['consistency_score'] = max(0, 10 - digital.github_streak_gaps)
        
        # Engineered: Work-life boundary violation
        features['boundary_violation_score'] = (
            digital.late_night_activity * 5 +
            digital.weekend_productivity_score * 0.5
        )
        
        # Engineered: Burnout velocity (rapid intensity without breaks)
        features['burnout_velocity'] = (
            digital.study_streak_days * 0.3 +
            features['boundary_violation_score'] * 0.7
        )
        
        # ============ Psychological Features ============
        psych = assessment.psychological
        
        features['mood_score'] = psych.mood_score
        features['motivation_level'] = psych.motivation_level
        features['anxiety_indicator'] = psych.anxiety_indicator
        features['job_satisfaction_score'] = psych.job_satisfaction_score
        features['sense_of_purpose_score'] = psych.sense_of_purpose_score
        
        # Engineered: Psychological distress index
        features['psychological_distress'] = (
            (5 - psych.mood_score) * 0.3 +
            (5 - psych.motivation_level) * 0.2 +
            psych.anxiety_indicator * 0.3 +
            (5 - psych.job_satisfaction_score) * 0.2
        )
        
        # Engineered: Emotional exhaustion
        features['emotional_exhaustion'] = (
            features['psychological_distress'] * 0.6 +
            (5 - psych.sense_of_purpose_score) * 0.4
        )
        
        # Engineered: Mental health resilience
        features['mental_resilience'] = (
            psych.mood_score * 0.25 +
            psych.motivation_level * 0.25 +
            (5 - psych.anxiety_indicator) * 0.25 +
            psych.sense_of_purpose_score * 0.25
        )
        
        # ============ Cross-Domain Interactions ============
        
        # Sleep × Work interaction
        features['sleep_work_imbalance'] = (
            features['sleep_debt_weekday'] * work.daily_work_hours / 10
        )
        
        # Psychological × Physical health
        features['psychosomatic_risk'] = (
            features['psychological_distress'] * 
            (1 + features['sedentary_risk'] + features['caffeine_dependency'])
        )
        
        # Digital behavior × Mental health
        features['digital_mental_strain'] = (
            features['boundary_violation_score'] * 
            (5 - psych.motivation_level) / 5
        )
        
        # Comprehensive burnout risk composite
        features['composite_risk_score'] = (
            features['strain_index'] * 0.25 +
            features['emotional_exhaustion'] * 0.25 +
            features['cognitive_load_index'] * 0.20 +
            features['burnout_velocity'] * 0.15 +
            features['psychosomatic_risk'] * 0.15
        )
        
        self.feature_names = list(features.keys())
        return features
    
    def transform_df(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Transform a DataFrame of raw signals into engineered features (batch mode)
        
        Args:
            df: DataFrame containing raw signal columns
            
        Returns:
            DataFrame with all engineered features
        """
        result = pd.DataFrame()
        
        # Helper to get column safely
        def get_col(name, default=0):
            return df[name] if name in df.columns else default

        # ============ Lifestyle Features ============
        result['sleep_hours_weekday'] = get_col('sleep_hours_weekday')
        result['sleep_hours_weekend'] = get_col('sleep_hours_weekend')
        result['sleep_consistency_score'] = get_col('sleep_consistency_score')
        
        optimal_sleep = 7.5
        result['sleep_debt_weekday'] = (optimal_sleep - result['sleep_hours_weekday']).clip(lower=0)
        result['sleep_debt_weekend'] = (optimal_sleep - result['sleep_hours_weekend']).clip(lower=0)
        result['sleep_variability'] = (result['sleep_hours_weekend'] - result['sleep_hours_weekday']).abs()
        
        result['sleep_quality_index'] = (
            result['sleep_consistency_score'] * 0.4 +
            (1 - result['sleep_debt_weekday'] / 5) * 10 * 0.6
        )
        
        result['exercise_frequency'] = get_col('exercise_frequency')
        result['caffeine_intake'] = get_col('caffeine_intake')
        result['screen_time_hours'] = get_col('screen_time_hours')
        
        result['caffeine_dependency'] = (get_col('caffeine_intake') > 3).astype(int)
        result['sedentary_risk'] = (get_col('exercise_frequency') < 2).astype(int)
        result['screen_overload'] = (get_col('screen_time_hours') > 10).astype(int)
        
        # ============ Work/Study Features ============
        result['daily_work_hours'] = get_col('daily_work_hours')
        result['task_switching_frequency'] = get_col('task_switching_frequency')
        result['deadline_pressure_score'] = get_col('deadline_pressure_score')
        result['overtime_frequency'] = get_col('overtime_frequency')
        result['break_frequency'] = get_col('break_frequency')
        
        result['cognitive_load_index'] = (
            result['daily_work_hours'] * 0.3 +
            result['task_switching_frequency'] / 10 * 0.3 +
            result['deadline_pressure_score'] * 0.4
        )
        
        result['overwork_indicator'] = (result['daily_work_hours'] > 9).astype(int)
        result['chronic_overtime'] = (result['overtime_frequency'] > 3).astype(int)
        
        result['recovery_capacity'] = (
            result['break_frequency'] * 0.5 +
            (10 - result['deadline_pressure_score']) * 0.5
        )
        
        sleep_avg = (result['sleep_hours_weekday'] * 5 + result['sleep_hours_weekend'] * 2) / 7
        result['strain_index'] = (
            result['daily_work_hours'] * (1 + result['deadline_pressure_score'] / 10)
        ) / sleep_avg.clip(lower=4)
        
        # ============ Digital Behavior Features ============
        result['github_commits_per_week'] = get_col('github_commits_per_week')
        result['github_streak_gaps'] = get_col('github_streak_gaps')
        result['study_streak_days'] = get_col('study_streak_days')
        result['late_night_activity'] = get_col('late_night_activity').astype(int)
        result['weekend_productivity_score'] = get_col('weekend_productivity_score')
        
        result['commit_intensity'] = (get_col('github_commits_per_week') / 20).clip(upper=2.0)
        result['consistency_score'] = (10 - result['github_streak_gaps']).clip(lower=0)
        
        result['boundary_violation_score'] = (
            result['late_night_activity'] * 5 +
            result['weekend_productivity_score'] * 0.5
        )
        
        result['burnout_velocity'] = (
            result['study_streak_days'] * 0.3 +
            result['boundary_violation_score'] * 0.7
        )
        
        # ============ Psychological Features ============
        result['mood_score'] = get_col('mood_score')
        result['motivation_level'] = get_col('motivation_level')
        result['anxiety_indicator'] = get_col('anxiety_indicator')
        result['job_satisfaction_score'] = get_col('job_satisfaction_score')
        result['sense_of_purpose_score'] = get_col('sense_of_purpose_score')
        
        result['psychological_distress'] = (
            (5 - result['mood_score']) * 0.3 +
            (5 - result['motivation_level']) * 0.2 +
            result['anxiety_indicator'] * 0.3 +
            (5 - result['job_satisfaction_score']) * 0.2
        )
        
        result['emotional_exhaustion'] = (
            result['psychological_distress'] * 0.6 +
            (5 - result['sense_of_purpose_score']) * 0.4
        )
        
        result['mental_resilience'] = (
            result['mood_score'] * 0.25 +
            result['motivation_level'] * 0.25 +
            (5 - result['anxiety_indicator']) * 0.25 +
            result['sense_of_purpose_score'] * 0.25
        )
        
        # ============ Cross-Domain Interactions ============
        result['sleep_work_imbalance'] = (
            result['sleep_debt_weekday'] * result['daily_work_hours'] / 10
        )
        
        result['psychosomatic_risk'] = (
            result['psychological_distress'] * 
            (1 + result['sedentary_risk'] + result['caffeine_dependency'])
        )
        
        result['digital_mental_strain'] = (
            result['boundary_violation_score'] * 
            (5 - result['motivation_level']) / 5
        )
        
        result['composite_risk_score'] = (
            result['strain_index'] * 0.25 +
            result['emotional_exhaustion'] * 0.25 +
            result['cognitive_load_index'] * 0.20 +
            result['burnout_velocity'] * 0.15 +
            result['psychosomatic_risk'] * 0.15
        )
        
        self.feature_names = result.columns.tolist()
        return result

    def get_feature_names(self) -> list:
        """Return list of all feature names"""
        return self.feature_names
    
    def to_dataframe(self, features: Dict[str, float]) -> pd.DataFrame:
        """Convert feature dict to pandas DataFrame"""
        return pd.DataFrame([features])

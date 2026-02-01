"""
BURNOUT-X ML Model Training Pipeline
Production-grade model training with synthetic data generation
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, classification_report, confusion_matrix
)
import xgboost as xgb
from typing import Tuple, Dict, Any
import joblib
from pathlib import Path
import json
from datetime import datetime
from loguru import logger
from app.ml.feature_engineering import FeatureEngineer


class SyntheticDataGenerator:
    """
    Generate realistic synthetic burnout data for model training
    Based on psychological research and burnout patterns
    """
    
    def __init__(self, n_samples: int = 5000, random_state: int = 42):
        self.n_samples = n_samples
        self.random_state = random_state
        np.random.seed(random_state)
    
    def generate(self) -> pd.DataFrame:
        """Generate synthetic dataset with realistic correlations"""
        
        data = {}
        n = self.n_samples
        
        # ============ Base Distributions ============
        
        # Lifestyle
        data['sleep_hours_weekday'] = np.clip(np.random.normal(6.8, 1.2, n), 4, 9)
        data['sleep_hours_weekend'] = np.clip(np.random.normal(7.5, 1.5, n), 5, 11)
        data['sleep_consistency_score'] = np.clip(np.random.normal(6.0, 2.0, n), 0, 10)
        data['exercise_frequency'] = np.clip(np.random.poisson(2.5, n), 0, 7)
        data['caffeine_intake'] = np.clip(np.random.poisson(2.8, n), 0, 10)
        data['screen_time_hours'] = np.clip(np.random.normal(9.0, 3.0, n), 2, 18)
        
        # Work/Study
        data['daily_work_hours'] = np.clip(np.random.normal(8.5, 2.5, n), 4, 16)
        data['task_switching_frequency'] = np.clip(np.random.poisson(30, n), 5, 100)
        data['deadline_pressure_score'] = np.clip(np.random.normal(6.0, 2.5, n), 0, 10)
        data['overtime_frequency'] = np.clip(np.random.poisson(2, n), 0, 7)
        data['break_frequency'] = np.clip(np.random.poisson(5, n), 0, 15)
        
        # Digital
        data['github_commits_per_week'] = np.clip(np.random.poisson(15, n), 0, 80)
        data['github_streak_gaps'] = np.clip(np.random.poisson(2, n), 0, 14)
        data['study_streak_days'] = np.clip(np.random.poisson(10, n), 0, 60)
        data['late_night_activity'] = np.random.binomial(1, 0.35, n)
        data['weekend_productivity_score'] = np.clip(np.random.normal(5.0, 2.5, n), 0, 10)
        
        # Psychological (these correlate with burnout)
        base_stress = np.random.normal(0, 1, n)
        data['mood_score'] = np.clip(3.5 - 0.8 * base_stress + np.random.normal(0, 0.5, n), 1, 5)
        data['motivation_level'] = np.clip(3.2 - 0.7 * base_stress + np.random.normal(0, 0.5, n), 1, 5)
        data['anxiety_indicator'] = np.clip(2.5 + 0.9 * base_stress + np.random.normal(0, 0.5, n), 1, 5)
        data['job_satisfaction_score'] = np.clip(3.3 - 0.6 * base_stress + np.random.normal(0, 0.5, n), 1, 5)
        data['sense_of_purpose_score'] = np.clip(3.4 - 0.5 * base_stress + np.random.normal(0, 0.5, n), 1, 5)
        
        df = pd.DataFrame(data)
        
        # ============ Generate Burnout Labels ============
        df['burnout_score'] = self._calculate_burnout_score(df)
        
        # Handle any NaN values in burnout_score
        df['burnout_score'] = df['burnout_score'].fillna(50.0)  # Default to medium risk
        
        # Ensure burnout_score is within bounds
        df['burnout_score'] = df['burnout_score'].clip(0, 100)
        
        df['burnout_category'] = pd.cut(
            df['burnout_score'],
            bins=[0, 40, 70, 85, 100],
            labels=['Low', 'Medium', 'High', 'Critical'],
            include_lowest=True
        )
        
        # Drop any remaining NaN rows (shouldn't be any, but safety check)
        df = df.dropna(subset=['burnout_category'])
        
        logger.info(f"Generated {n} synthetic samples")
        logger.info(f"Burnout distribution:\n{df['burnout_category'].value_counts()}")
        
        return df
    
    def _calculate_burnout_score(self, df: pd.DataFrame) -> np.ndarray:
        """Calculate burnout score based on research-backed formula"""
        
        # Sleep deprivation impact (0-30)
        sleep_avg = (df['sleep_hours_weekday'] * 5 + df['sleep_hours_weekend'] * 2) / 7
        sleep_deficit = np.clip((7.5 - sleep_avg) * 4, 0, 30)
        
        # Work overload (0-25)
        work_overload = np.clip((df['daily_work_hours'] - 8) * 2.5 + df['overtime_frequency'] * 2, 0, 25)
        
        # Cognitive strain (0-20)
        cognitive_strain = np.clip(
            df['task_switching_frequency'] / 100 * 10 +
            df['deadline_pressure_score'] * 1.0,
            0, 20
        )
        
        # Psychological distress (0-30)
        psych_distress = np.clip(
            (5 - df['mood_score']) * 2.5 +
            (5 - df['motivation_level']) * 2.0 +
            df['anxiety_indicator'] * 2.5 +
            (5 - df['job_satisfaction_score']) * 2.0 +
            (5 - df['sense_of_purpose_score']) * 1.5,
            0, 30
        )
        
        # Recovery deficit (0-20)
        recovery_deficit = np.clip(
            (7 - df['exercise_frequency']) * 1.2 +
            df['late_night_activity'] * 6 +
            (10 - df['sleep_consistency_score']) * 1.0 +
            (10 - df['weekend_productivity_score']) * 0.5,
            0, 20
        )
        
        # Composite score (weighted to get good distribution)
        burnout_score = (
            sleep_deficit * 0.25 +
            work_overload * 0.25 +
            cognitive_strain * 0.15 +
            psych_distress * 0.25 +
            recovery_deficit * 0.10
        )
        
        # Scale to 0-100 and add noise for realism
        # Base max is ~26.25. Let's scale it so average is around 50 and max is ~95 before noise
        burnout_score = burnout_score * 3.8 + 5 # Scale up and shift
        burnout_score += np.random.normal(0, 10, len(df))  # More variance
        
        return np.clip(burnout_score, 0, 100)


class BurnoutModelTrainer:
    """
    Enterprise-grade XGBoost model training with validation
    """
    
    def __init__(self, model_dir: str = "./models"):
        self.model_dir = Path(model_dir)
        self.model_dir.mkdir(parents=True, exist_ok=True)
        
        self.model = None
        self.scaler = None
        self.feature_names = None
        self.metrics = {}
    
    def train(
        self,
        X: pd.DataFrame,
        y: pd.Series,
        test_size: float = 0.2,
        cv_folds: int = 5
    ) -> Dict[str, Any]:
        """
        Train XGBoost model with cross-validation
        
        Args:
            X: Feature matrix
            y: Target labels (burnout categories)
            test_size: Test set proportion
            cv_folds: Cross-validation folds
        
        Returns:
            Training metrics dictionary
        """
        logger.info("Starting model training...")
        
        # Store feature names
        self.feature_names = X.columns.tolist()
        
        # Encode labels
        label_map = {'Low': 0, 'Medium': 1, 'High': 2, 'Critical': 3}
        y_encoded = y.map(label_map)
        
        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=test_size, random_state=42, stratify=y_encoded
        )
        
        # Feature scaling
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # XGBoost model
        self.model = xgb.XGBClassifier(
            n_estimators=200,
            max_depth=6,
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            objective='multi:softprob',
            num_class=4,
            random_state=42,
            eval_metric='mlogloss'
        )
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        
        # Cross-validation
        cv_scores = cross_val_score(
            self.model, X_train_scaled, y_train,
            cv=StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=42),
            scoring='f1_weighted'
        )
        
        # Predictions
        y_pred = self.model.predict(X_test_scaled)
        y_pred_proba = self.model.predict_proba(X_test_scaled)
        
        # Calculate metrics
        self.metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision_weighted': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall_weighted': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1_weighted': f1_score(y_test, y_pred, average='weighted', zero_division=0),
            'cv_mean': cv_scores.mean(),
            'cv_std': cv_scores.std(),
            'confusion_matrix': confusion_matrix(y_test, y_pred).tolist(),
            'classification_report': classification_report(
                y_test, y_pred,
                labels=[0, 1, 2, 3],  # Specify all possible labels
                target_names=['Low', 'Medium', 'High', 'Critical'],
                output_dict=True,
                zero_division=0
            )
        }
        
        logger.info(f"Model trained successfully!")
        logger.info(f"Accuracy: {self.metrics['accuracy']:.3f}")
        logger.info(f"F1 Score: {self.metrics['f1_weighted']:.3f}")
        logger.info(f"CV Score: {self.metrics['cv_mean']:.3f} (+/- {self.metrics['cv_std']:.3f})")
        
        return self.metrics
    
    def save_model(self, version: str = "v1.0"):
        """Save trained model and artifacts"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save model
        model_path = self.model_dir / f"burnout_model_{version}.pkl"
        joblib.dump(self.model, model_path)
        logger.info(f"Model saved to {model_path}")
        
        # Save scaler
        scaler_path = self.model_dir / f"scaler_{version}.pkl"
        joblib.dump(self.scaler, scaler_path)
        logger.info(f"Scaler saved to {scaler_path}")
        
        # Save metadata
        metadata = {
            'version': version,
            'trained_at': timestamp,
            'feature_names': self.feature_names,
            'metrics': self.metrics,
            'model_params': self.model.get_params()
        }
        
        metadata_path = self.model_dir / f"model_metadata_{version}.json"
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        logger.info(f"Metadata saved to {metadata_path}")
        
        return {
            'model_path': str(model_path),
            'scaler_path': str(scaler_path),
            'metadata_path': str(metadata_path)
        }


def train_burnout_model(n_samples: int = 5000) -> Dict[str, Any]:
    """
    Complete training pipeline
    
    Args:
        n_samples: Number of synthetic samples to generate
    
    Returns:
        Training results and file paths
    """
    logger.info("=" * 60)
    logger.info("BURNOUT-X MODEL TRAINING PIPELINE")
    logger.info("=" * 60)
    
    # Generate synthetic data
    generator = SyntheticDataGenerator(n_samples=n_samples)
    df = generator.generate()
    
    # Prepare features and target
    # Transform raw data into engineered features
    engineer = FeatureEngineer()
    X_engineered = engineer.transform_df(df)
    
    # Ensure target columns are not in features
    feature_cols = [col for col in X_engineered.columns if col not in ['burnout_score', 'burnout_category']]
    X = X_engineered[feature_cols]
    y = df['burnout_category']
    
    # Train model
    trainer = BurnoutModelTrainer()
    metrics = trainer.train(X, y)
    
    # Save model
    paths = trainer.save_model(version="v1.0")
    
    logger.info("=" * 60)
    logger.info("TRAINING COMPLETE")
    logger.info("=" * 60)
    
    return {
        'metrics': metrics,
        'paths': paths,
        'data_shape': df.shape
    }


if __name__ == "__main__":
    # Run training pipeline
    results = train_burnout_model(n_samples=5000)
    print(json.dumps(results['metrics'], indent=2))

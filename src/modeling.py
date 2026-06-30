"""Classification modeling for loan default prediction."""

from __future__ import annotations

import logging
import os

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

from src.config import MODEL_DIR, RANDOM_STATE, TARGET

LOGGER = logging.getLogger(__name__)


def train_models(df: pd.DataFrame) -> pd.DataFrame:
    """Train and compare default prediction models."""
    features = [
        "annual_income",
        "loan_amount",
        "loan_term_months",
        "credit_score",
        "credit_history_years",
        "previous_default_flag",
        "debt_to_income_ratio",
        "loan_to_income_ratio",
        "loan_burden_percentage",
        "age",
        "employment_type",
        "loan_purpose",
        "property_area",
        "gender",
        "married",
        "education",
    ]
    x = df[features]
    y = df[TARGET]
    categorical = x.select_dtypes(include=["object", "category", "string"]).columns.tolist()
    numeric = [col for col in x.columns if col not in categorical]
    preprocessor = ColumnTransformer(
        [
            ("num", StandardScaler(), numeric),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ]
    )
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE),
        "Decision Tree": DecisionTreeClassifier(max_depth=6, class_weight="balanced", random_state=RANDOM_STATE),
        "Random Forest": RandomForestClassifier(
            n_estimators=80,
            max_depth=8,
            min_samples_leaf=12,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
    }
    if os.getenv("ENABLE_XGBOOST", "0") == "1":
        try:
            from xgboost import XGBClassifier

            models["XGBoost"] = XGBClassifier(
                n_estimators=80,
                max_depth=3,
                learning_rate=0.08,
                subsample=0.9,
                colsample_bytree=0.9,
                eval_metric="logloss",
                random_state=RANDOM_STATE,
            )
        except Exception as exc:  # pragma: no cover
            LOGGER.warning("XGBoost unavailable: %s", exc)

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE)
    rows = []
    best_name = ""
    best_auc = -1.0
    best_pipeline = None
    cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=RANDOM_STATE)

    for name, model in models.items():
        pipeline = Pipeline([("preprocessor", preprocessor), ("model", model)])
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_test)
        probabilities = pipeline.predict_proba(x_test)[:, 1]
        auc = roc_auc_score(y_test, probabilities)
        rows.append(
            {
                "model": name,
                "accuracy": round(accuracy_score(y_test, predictions), 3),
                "precision": round(precision_score(y_test, predictions), 3),
                "recall": round(recall_score(y_test, predictions), 3),
                "f1_score": round(f1_score(y_test, predictions), 3),
                "roc_auc": round(auc, 3),
                "cv_roc_auc": round(cross_val_score(pipeline, x, y, cv=cv, scoring="roc_auc").mean(), 3),
            }
        )
        if auc > best_auc:
            best_auc = auc
            best_name = name
            best_pipeline = pipeline

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    if best_pipeline is not None:
        joblib.dump(best_pipeline, MODEL_DIR / "best_default_model.joblib")
    LOGGER.info("Best model: %s with ROC-AUC %.3f", best_name, best_auc)
    return pd.DataFrame(rows).sort_values("roc_auc", ascending=False)

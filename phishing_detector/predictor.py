from typing import Dict

import joblib
import pandas as pd

from .config import MODEL_PATH
from .features import extract_url_features


class PhishingModel:
    """
    Thin wrapper around the trained model for prediction.
    """

    def __init__(self, model_path: str = str(MODEL_PATH)) -> None:
        self.model_path = model_path
        self.model = None
        self.feature_names = None
        self._load_model()

    def _load_model(self) -> None:
        artifact = joblib.load(self.model_path)
        self.model = artifact["model"]
        self.feature_names = artifact["feature_names"]

    def predict(self, url: str) -> Dict[str, float]:
        """
        Predict whether a given URL is phishing or legitimate.

        Returns:
            {
                "label": 0 or 1,
                "probability_phishing": float (0-1),
                "probability_legit": float (0-1)
            }
        """
        feats = extract_url_features(url).to_dict()

        
        df = pd.DataFrame([feats])[self.feature_names]

        proba = self.model.predict_proba(df)[0]
        label = int(self.model.predict(df)[0])

        return {
            "label": label,
            "probability_phishing": float(proba[1]),
            "probability_legit": float(proba[0]),
        }

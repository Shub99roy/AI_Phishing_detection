from typing import Tuple
import pandas as pd

from .config import DATASET_PATH
from .features import extract_url_features


def load_raw_dataset() -> pd.DataFrame:
    """
    Loads a CSV with columns: 'url', 'label'
    Any extra columns (like 'source') are ignored.
    """
    df = pd.read_csv(DATASET_PATH)


    df.columns = [c.strip().lower() for c in df.columns]

    if "url" not in df.columns or "label" not in df.columns:
        raise ValueError(
            f"Dataset must contain columns 'url' and 'label'. Found: {list(df.columns)}"
        )

    
    df = df[["url", "label"]].dropna(subset=["url", "label"])

    return df


def build_feature_dataframe(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Takes the raw dataframe with columns ['url', 'label'],
    builds numeric features from each URL using extract_url_features(),
    and returns X (features) and y (labels).
    """
    feature_dicts = []

    
    urls = df["url"].astype(str)
    labels = df["label"]

    for url in urls:
        feats = extract_url_features(url).to_dict()
        feature_dicts.append(feats)

    X = pd.DataFrame(feature_dicts)
    y = labels.astype(int)

    return X, y

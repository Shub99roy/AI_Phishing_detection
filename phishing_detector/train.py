import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from .config import MODEL_PATH
from .data_loader import load_raw_dataset, build_feature_dataframe


def train_model(random_state: int = 42) -> None:
    """
    Train a RandomForest model on URL features and save it to disk.
    """
    print("[INFO] Loading dataset...")
    df = load_raw_dataset()

    print(f"[INFO] Loaded {len(df)} samples")
    X, y = build_feature_dataframe(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state, stratify=y
    )

    print("[INFO] Training RandomForestClassifier...")
    clf = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        min_samples_split=4,
        min_samples_leaf=2,
        n_jobs=-1,
        class_weight="balanced",
        random_state=random_state,
    )

    clf.fit(X_train, y_train)

    print("[INFO] Evaluating model...")
    y_pred = clf.predict(X_test)

    print("\n[CONFUSION MATRIX]")
    print(confusion_matrix(y_test, y_pred))

    print("\n[CLASSIFICATION REPORT]")
    print(classification_report(y_test, y_pred, digits=4))

    print(f"[INFO] Saving model to {MODEL_PATH}")
    joblib.dump(
        {
            "model": clf,
            "feature_names": list(X.columns),
        },
        MODEL_PATH,
    )
    print("[INFO] Training complete.")


if __name__ == "__main__":
    train_model()

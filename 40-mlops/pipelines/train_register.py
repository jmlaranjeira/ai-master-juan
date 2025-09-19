from __future__ import annotations

import mlflow
import mlflow.sklearn
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

mlflow.set_experiment("classic-register")

if __name__ == "__main__":
    X, y = load_breast_cancer(return_X_y=True, as_frame=True)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    with mlflow.start_run() as run:
        clf = RandomForestClassifier(n_estimators=300, random_state=42)
        clf.fit(Xtr, ytr)
        proba = clf.predict_proba(Xte)[:, 1]
        auc = roc_auc_score(yte, proba)
        mlflow.log_metric("roc_auc", auc)
        mlflow.sklearn.log_model(
            clf, artifact_path="model", registered_model_name="classic_model"
        )
        print({"run_id": run.info.run_id, "roc_auc": auc})

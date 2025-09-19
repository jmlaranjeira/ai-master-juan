from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ARTIFACTS = Path(__file__).resolve().parents[1] / "artifacts"
ARTIFACTS.mkdir(parents=True, exist_ok=True)

# Ejemplo: dataset sintético si no hay datos reales
np.random.seed(42)
N = 1000
X_num = np.random.randn(N, 3)
X_cat = np.random.choice(["a", "b", "c"], size=(N, 1))
y = (
    X_num[:, 0] + 0.5 * (X_cat[:, 0] == "a").astype(float) + np.random.randn(N) * 0.5
    > 0
).astype(int)

df = pd.DataFrame(X_num, columns=["n1", "n2", "n3"])
df["cat1"] = X_cat
df["target"] = y

X = df.drop("target", axis=1)
y = df["target"]

num_feats = ["n1", "n2", "n3"]
cat_feats = ["cat1"]

pre = ColumnTransformer(
    transformers=[
        (
            "num",
            Pipeline([("imp", SimpleImputer()), ("sc", StandardScaler())]),
            num_feats,
        ),
        (
            "cat",
            Pipeline(
                [
                    ("imp", SimpleImputer(strategy="most_frequent")),
                    ("oh", OneHotEncoder()),
                ]
            ),
            cat_feats,
        ),
    ]
)

pipe = Pipeline(
    steps=[
        ("pre", pre),
        ("clf", RandomForestClassifier(n_estimators=200, random_state=42)),
    ]
)

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
pipe.fit(X_tr, y_tr)

pred = pipe.predict(X_te)
proba = pipe.predict_proba(X_te)[:, 1]
auc = roc_auc_score(y_te, proba)
print(classification_report(y_te, pred))
print({"roc_auc": auc})

joblib.dump(pipe, ARTIFACTS / "model.joblib")
print(f"Saved model → {ARTIFACTS / 'model.joblib'}")

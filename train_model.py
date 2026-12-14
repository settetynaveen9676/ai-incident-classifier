import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("dataset.csv")

for target in ["category", "priority"]:

    X_train, X_test, y_train, y_test = train_test_split(
        df["incident"],
        df[target],
        test_size=0.3,
        random_state=42,
        stratify=df[target]
    )

    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(f"\n{target.upper()} MODEL")
    print("Accuracy:", accuracy_score(y_test, predictions))
    print(classification_report(
        y_test, predictions, zero_division=0
    ))

    model.fit(df["incident"], df[target])

    joblib.dump(model, f"{target}_model.pkl")

    print(f"{target}_model.pkl saved successfully")

print("\nAI model training completed!")
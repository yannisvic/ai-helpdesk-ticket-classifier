from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "helpdesk_tickets.csv"

CATEGORY_MODEL_PATH = PROJECT_ROOT / "models" / "ticket_category_classifier.joblib"
PRIORITY_MODEL_PATH = PROJECT_ROOT / "models" / "ticket_priority_classifier.joblib"

CATEGORY_REPORT_PATH = PROJECT_ROOT / "reports" / "category_classification_report.txt"
PRIORITY_REPORT_PATH = PROJECT_ROOT / "reports" / "priority_classification_report.txt"

CATEGORY_CONFUSION_MATRIX_PATH = PROJECT_ROOT / "reports" / "category_confusion_matrix.csv"
PRIORITY_CONFUSION_MATRIX_PATH = PROJECT_ROOT / "reports" / "priority_confusion_matrix.csv"


def train_classifier(df, target_column, model_path, report_path, matrix_path):
    print(f"\nTraining model for target: {target_column}")

    X = df["ticket_text"]
    y = df[target_column]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
    )

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    model = LogisticRegression(
        max_iter=1000,
    )

    model.fit(X_train_tfidf, y_train)

    predictions = model.predict(X_test_tfidf)

    accuracy = accuracy_score(y_test, predictions)

    report = classification_report(
        y_test,
        predictions,
    )

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=model.classes_,
    )

    confusion_df = pd.DataFrame(
        matrix,
        index=model.classes_,
        columns=model.classes_,
    )

    print("\nAccuracy:")
    print(accuracy)

    print("\nClassification Report:")
    print(report)

    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(f"AI Helpdesk Ticket Classifier - {target_column} Model Evaluation\n")
        file.write("=" * 70)
        file.write("\n\n")
        file.write(f"Accuracy: {accuracy:.4f}\n\n")
        file.write("Classification Report:\n")
        file.write(report)
        file.write("\n\nNote:\n")
        file.write(
            "The current dataset is synthetic and template-based. "
            "High evaluation scores are expected and should not be interpreted as production-level performance."
        )

    confusion_df.to_csv(matrix_path)

    joblib.dump(
        {
            "model": model,
            "vectorizer": vectorizer,
            "target_column": target_column,
        },
        model_path,
    )

    print(f"\nModel saved to:\n{model_path}")
    print(f"Evaluation report saved to:\n{report_path}")
    print(f"Confusion matrix saved to:\n{matrix_path}")


if __name__ == "__main__":
    print("Loading dataset...")

    df = pd.read_csv(DATASET_PATH)

    print(f"Rows: {len(df)}")

    train_classifier(
        df=df,
        target_column="category",
        model_path=CATEGORY_MODEL_PATH,
        report_path=CATEGORY_REPORT_PATH,
        matrix_path=CATEGORY_CONFUSION_MATRIX_PATH,
    )

    train_classifier(
        df=df,
        target_column="priority",
        model_path=PRIORITY_MODEL_PATH,
        report_path=PRIORITY_REPORT_PATH,
        matrix_path=PRIORITY_CONFUSION_MATRIX_PATH,
    )
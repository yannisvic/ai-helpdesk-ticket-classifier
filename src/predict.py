from pathlib import Path

import joblib

from business_rules import (
    get_department,
    get_explanation,
    get_suggested_response,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

CATEGORY_MODEL_PATH = PROJECT_ROOT / "models" / "ticket_category_classifier.joblib"
PRIORITY_MODEL_PATH = PROJECT_ROOT / "models" / "ticket_priority_classifier.joblib"


def load_model(model_path):
    model_bundle = joblib.load(model_path)
    return model_bundle["model"], model_bundle["vectorizer"]


def predict_with_model(ticket_text, model_path):
    model, vectorizer = load_model(model_path)

    ticket_vector = vectorizer.transform([ticket_text])

    prediction = model.predict(ticket_vector)[0]

    probabilities = model.predict_proba(ticket_vector)[0]
    confidence_score = float(max(probabilities))

    return prediction, round(confidence_score, 2)


def predict_ticket(ticket_text):
    if not ticket_text or not ticket_text.strip():
        raise ValueError("Ticket text cannot be empty.")

    predicted_category, category_confidence = predict_with_model(
        ticket_text=ticket_text,
        model_path=CATEGORY_MODEL_PATH,
    )

    predicted_priority, priority_confidence = predict_with_model(
        ticket_text=ticket_text,
        model_path=PRIORITY_MODEL_PATH,
    )

    department = get_department(predicted_category)
    explanation = get_explanation(predicted_category)
    suggested_response = get_suggested_response(predicted_category)

    return {
        "ticket_text": ticket_text,
        "predicted_category": predicted_category,
        "category_confidence": category_confidence,
        "predicted_priority": predicted_priority,
        "priority_confidence": priority_confidence,
        "department": department,
        "explanation": explanation,
        "suggested_response": suggested_response,
    }


if __name__ == "__main__":
    sample_ticket = "My VPN disconnects every few minutes."

    result = predict_ticket(sample_ticket)

    print("Prediction result:")
    print(result)
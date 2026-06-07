from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT / "src"))

from predict import predict_ticket


def test_prediction_returns_dictionary():
    result = predict_ticket(
        "My VPN disconnects every few minutes."
    )

    assert isinstance(result, dict)


def test_prediction_contains_required_fields():
    result = predict_ticket(
        "My VPN disconnects every few minutes."
    )

    required_fields = [
        "ticket_text",
        "predicted_category",
        "category_confidence",
        "predicted_priority",
        "priority_confidence",
        "department",
        "explanation",
        "suggested_response",
    ]

    for field in required_fields:
        assert field in result


def test_category_confidence_is_valid():
    result = predict_ticket(
        "My VPN disconnects every few minutes."
    )

    confidence = result["category_confidence"]

    assert 0 <= confidence <= 1


def test_priority_confidence_is_valid():
    result = predict_ticket(
        "My VPN disconnects every few minutes."
    )

    confidence = result["priority_confidence"]

    assert 0 <= confidence <= 1


def test_empty_ticket_raises_error():
    try:
        predict_ticket("")
        assert False
    except ValueError:
        assert True
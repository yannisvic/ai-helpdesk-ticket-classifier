from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "helpdesk_tickets.csv"


def test_dataset_exists():
    assert DATASET_PATH.exists()


def test_dataset_has_required_columns():
    df = pd.read_csv(DATASET_PATH)

    required_columns = [
        "ticket_id",
        "ticket_text",
        "category",
        "priority",
        "department",
        "created_at",
        "status",
    ]

    for column in required_columns:
        assert column in df.columns


def test_dataset_is_not_empty():
    df = pd.read_csv(DATASET_PATH)

    assert len(df) > 0
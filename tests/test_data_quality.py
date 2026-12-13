from pathlib import Path

import pandas as pd
import pytest


# Project directory
ROOT_DIR = Path(__file__).resolve().parent.parent

# Raw dataset location
RAW_DATA = ROOT_DIR / "data" / "raw" / "hotel_bookings.csv"


@pytest.fixture(scope="module")
def dataset():
    """Load the dataset for testing."""
    return pd.read_csv(RAW_DATA)


def test_dataset_exists():
    """Check whether the dataset exists."""
    assert RAW_DATA.is_file(), "Dataset file not found"


def test_dataset_not_empty(dataset):
    """Check whether the dataset contains records."""
    assert not dataset.empty, "Dataset is empty"


def test_required_columns(dataset):
    """Check whether important columns exist."""
    required_columns = [
        "hotel",
        "is_canceled",
        "lead_time",
        "adr",
        "country",
        "arrival_date_month"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in dataset.columns
    ]

    assert not missing_columns, (
        f"Missing columns: {missing_columns}"
    )


def test_cancellation_values(dataset):
    """Check whether cancellation values are valid."""
    assert dataset["is_canceled"].isin([0, 1]).all()


def test_lead_time(dataset):
    """Check whether lead time is non-negative."""
    assert dataset["lead_time"].ge(0).all()


def test_numeric_columns(dataset):
    """Check whether important columns are numeric."""
    numeric_columns = [
        "lead_time",
        "adr",
        "is_canceled"
    ]

    for column in numeric_columns:
        assert pd.api.types.is_numeric_dtype(
            dataset[column]
        ), f"{column} must be numeric"


def test_hotel_categories(dataset):
    """Check whether hotel categories are valid."""
    valid_hotels = ["City Hotel", "Resort Hotel"]

    assert dataset["hotel"].isin(valid_hotels).all()


def test_arrival_months(dataset):
    """Check whether arrival months are valid."""
    valid_months = [
        "January", "February", "March",
        "April", "May", "June",
        "July", "August", "September",
        "October", "November", "December"
    ]

    assert dataset["arrival_date_month"].isin(
        valid_months
    ).all()
import pandas as pd


def load_hr_data(file_path: str) -> pd.DataFrame:
    """Load HR data and normalize date columns."""
    data = pd.read_csv(file_path)

    data["hire_date"] = pd.to_datetime(data["hire_date"], errors="coerce")
    data["exit_date"] = pd.to_datetime(data["exit_date"], errors="coerce")

    numeric_columns = [
        "salary",
        "satisfaction_score",
        "performance_score",
        "manager_rating",
        "overtime_hours_per_month",
        "training_hours",
        "years_at_company",
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    return data

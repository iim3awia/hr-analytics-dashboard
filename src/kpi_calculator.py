import pandas as pd


def calculate_summary_kpis(data: pd.DataFrame) -> dict:
    """Calculate high-level workforce KPIs."""
    total_employees = len(data)

    if total_employees == 0:
        return {
            "total_employees": 0,
            "active_employees": 0,
            "attrition_rate": 0,
            "average_salary": 0,
            "average_satisfaction": 0,
            "average_performance": 0,
        }

    active_employees = int((data["status"] == "Active").sum())
    exited_employees = int((data["status"] == "Exited").sum())
    attrition_rate = exited_employees / total_employees * 100

    return {
        "total_employees": total_employees,
        "active_employees": active_employees,
        "attrition_rate": round(attrition_rate, 1),
        "average_salary": round(data["salary"].mean(), 0),
        "average_satisfaction": round(data["satisfaction_score"].mean(), 2),
        "average_performance": round(data["performance_score"].mean(), 2),
    }


def department_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize employee count, salary, satisfaction, and performance by department."""
    if data.empty:
        return pd.DataFrame()

    grouped = data.groupby("department").agg(
        employee_count=("employee_id", "count"),
        avg_salary=("salary", "mean"),
        avg_satisfaction=("satisfaction_score", "mean"),
        avg_performance=("performance_score", "mean"),
        avg_overtime=("overtime_hours_per_month", "mean"),
    ).reset_index()

    grouped["avg_salary"] = grouped["avg_salary"].round(0)
    grouped["avg_satisfaction"] = grouped["avg_satisfaction"].round(2)
    grouped["avg_performance"] = grouped["avg_performance"].round(2)
    grouped["avg_overtime"] = grouped["avg_overtime"].round(1)

    return grouped.sort_values("employee_count", ascending=False)


def hiring_source_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Compare hiring sources by employee count and average quality signals."""
    if data.empty:
        return pd.DataFrame()

    grouped = data.groupby("hiring_source").agg(
        employees_hired=("employee_id", "count"),
        avg_satisfaction=("satisfaction_score", "mean"),
        avg_performance=("performance_score", "mean"),
        avg_years_at_company=("years_at_company", "mean"),
    ).reset_index()

    grouped["avg_satisfaction"] = grouped["avg_satisfaction"].round(2)
    grouped["avg_performance"] = grouped["avg_performance"].round(2)
    grouped["avg_years_at_company"] = grouped["avg_years_at_company"].round(1)

    return grouped.sort_values("employees_hired", ascending=False)


def attrition_by_department(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate attrition rate by department."""
    if data.empty:
        return pd.DataFrame()

    grouped = data.groupby("department").agg(
        total_employees=("employee_id", "count"),
        exited_employees=("status", lambda values: (values == "Exited").sum()),
        avg_satisfaction=("satisfaction_score", "mean"),
        avg_overtime=("overtime_hours_per_month", "mean"),
    ).reset_index()

    grouped["attrition_rate"] = (
        grouped["exited_employees"] / grouped["total_employees"] * 100
    ).round(1)
    grouped["avg_satisfaction"] = grouped["avg_satisfaction"].round(2)
    grouped["avg_overtime"] = grouped["avg_overtime"].round(1)

    return grouped.sort_values("attrition_rate", ascending=False)


def high_risk_employees(data: pd.DataFrame) -> pd.DataFrame:
    """Return active employees with signals that may deserve management attention."""
    if data.empty:
        return pd.DataFrame()

    filtered = data[
        (data["status"] == "Active")
        & (
            (data["satisfaction_score"] <= 2.6)
            | (data["performance_score"] <= 2.8)
            | (data["overtime_hours_per_month"] >= 30)
        )
    ].copy()

    columns = [
        "employee_id",
        "employee_name",
        "department",
        "job_title",
        "satisfaction_score",
        "performance_score",
        "overtime_hours_per_month",
        "manager_rating",
        "years_at_company",
    ]

    return filtered[columns].sort_values(
        ["satisfaction_score", "performance_score", "overtime_hours_per_month"],
        ascending=[True, True, False],
    )


def work_model_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize satisfaction and performance by work model."""
    if data.empty:
        return pd.DataFrame()

    grouped = data.groupby("work_model").agg(
        employee_count=("employee_id", "count"),
        avg_satisfaction=("satisfaction_score", "mean"),
        avg_performance=("performance_score", "mean"),
        avg_overtime=("overtime_hours_per_month", "mean"),
    ).reset_index()

    grouped["avg_satisfaction"] = grouped["avg_satisfaction"].round(2)
    grouped["avg_performance"] = grouped["avg_performance"].round(2)
    grouped["avg_overtime"] = grouped["avg_overtime"].round(1)

    return grouped.sort_values("employee_count", ascending=False)

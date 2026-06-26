import pandas as pd

from src.kpi_calculator import (
    calculate_summary_kpis,
    department_summary,
    attrition_by_department,
    high_risk_employees,
)
from src.insight_rules import satisfaction_label, risk_badge, generate_management_notes


def test_calculate_summary_kpis():
    df = pd.DataFrame({
        "employee_id": [1, 2, 3],
        "status": ["Active", "Exited", "Active"],
        "salary": [50000, 60000, 70000],
        "satisfaction_score": [4.0, 3.0, 5.0],
        "performance_score": [4.2, 3.3, 4.8],
    })

    result = calculate_summary_kpis(df)

    assert result["total_employees"] == 3
    assert result["active_employees"] == 2
    assert result["attrition_rate"] == 33.3
    assert result["average_salary"] == 60000


def test_department_summary():
    df = pd.DataFrame({
        "employee_id": [1, 2, 3],
        "department": ["HR", "HR", "Engineering"],
        "salary": [50000, 60000, 80000],
        "satisfaction_score": [4.1, 3.9, 4.4],
        "performance_score": [4.0, 3.8, 4.5],
        "overtime_hours_per_month": [10, 15, 20],
    })

    result = department_summary(df)

    assert "employee_count" in result.columns
    assert len(result) == 2


def test_attrition_by_department():
    df = pd.DataFrame({
        "employee_id": [1, 2, 3, 4],
        "department": ["HR", "HR", "Engineering", "Engineering"],
        "status": ["Active", "Exited", "Active", "Active"],
        "satisfaction_score": [4.0, 2.0, 4.5, 4.2],
        "overtime_hours_per_month": [10, 20, 15, 18],
    })

    result = attrition_by_department(df)

    hr_row = result[result["department"] == "HR"].iloc[0]
    assert hr_row["attrition_rate"] == 50.0


def test_high_risk_employees():
    df = pd.DataFrame({
        "employee_id": [1, 2],
        "employee_name": ["A", "B"],
        "department": ["HR", "Engineering"],
        "job_title": ["Recruiter", "Developer"],
        "status": ["Active", "Active"],
        "satisfaction_score": [2.1, 4.5],
        "performance_score": [3.2, 4.5],
        "overtime_hours_per_month": [12, 10],
        "manager_rating": [3.0, 4.5],
        "years_at_company": [1.2, 3.4],
    })

    result = high_risk_employees(df)

    assert len(result) == 1
    assert result.iloc[0]["employee_name"] == "A"


def test_insight_rules():
    assert satisfaction_label(4.5) == "Excellent"
    assert satisfaction_label(2.5) == "Low"

    row = {"satisfaction_score": 2.0, "overtime_hours_per_month": 20}
    assert risk_badge(row) == "High"


def test_generate_management_notes():
    table = pd.DataFrame({
        "department": ["Sales"],
        "attrition_rate": [25.0],
        "avg_satisfaction": [2.6],
        "avg_overtime": [31.0],
    })

    notes = generate_management_notes(table)

    assert len(notes) >= 2

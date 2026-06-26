def satisfaction_label(score: float) -> str:
    """Convert a satisfaction score into a readable label."""
    if score >= 4.2:
        return "Excellent"
    if score >= 3.4:
        return "Healthy"
    if score >= 2.8:
        return "Watch"
    return "Low"


def risk_badge(row) -> str:
    """Assign a simple support risk level."""
    if row["satisfaction_score"] <= 2.2 or row["overtime_hours_per_month"] >= 36:
        return "High"
    return "Medium"


def generate_management_notes(attrition_table):
    """Generate simple management notes from the attrition table."""
    if attrition_table.empty:
        return ["No department data available for the selected filters."]

    notes = []
    highest = attrition_table.iloc[0]

    notes.append(
        f"{highest['department']} has the highest attrition rate at "
        f"{highest['attrition_rate']}%. Review workload, manager support, and retention drivers."
    )

    low_satisfaction = attrition_table[attrition_table["avg_satisfaction"] < 3.0]
    if not low_satisfaction.empty:
        departments = ", ".join(low_satisfaction["department"].tolist())
        notes.append(
            f"Low satisfaction detected in: {departments}. Consider pulse surveys or manager check-ins."
        )

    high_overtime = attrition_table[attrition_table["avg_overtime"] >= 28]
    if not high_overtime.empty:
        departments = ", ".join(high_overtime["department"].tolist())
        notes.append(
            f"High overtime detected in: {departments}. This may increase burnout and attrition risk."
        )

    if len(notes) == 1:
        notes.append("Overall satisfaction and overtime patterns look stable for the selected filters.")

    return notes

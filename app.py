import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.data_loader import load_hr_data
from src.kpi_calculator import (
    calculate_summary_kpis,
    department_summary,
    hiring_source_summary,
    attrition_by_department,
    high_risk_employees,
    work_model_summary,
)
from src.insight_rules import satisfaction_label, risk_badge, generate_management_notes
from src.style import apply_custom_style


st.set_page_config(
    page_title="HRInsight Dashboard",
    page_icon="📊",
    layout="wide",
)

apply_custom_style()


@st.cache_data
def get_data():
    return load_hr_data("data/sample_hr_data.csv")


data = get_data()

# Header
logo_col, title_col = st.columns([1, 6])
with logo_col:
    st.image("assets/hrinsight_logo.png", width=96)

with title_col:
    st.markdown(
        """
        <div class="hero">
            <p class="eyebrow">People Analytics Portfolio Project</p>
            <h1>HRInsight Dashboard</h1>
            <p class="subtitle">
                A clean executive dashboard for workforce trends, attrition, satisfaction, and talent risk.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Sidebar
with st.sidebar:
    st.image("assets/hrinsight_logo.png", width=180)
    st.markdown("## HRInsight")
    st.caption("People • Analytics • Impact")

    st.markdown(
        """
        <div class="aiko-note">
            <b>Aiko's note ✦</b><br>
            Small signals matter. Low satisfaction + high overtime often deserves a human conversation before it becomes attrition.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Filters")
    selected_departments = st.multiselect(
        "Department",
        sorted(data["department"].unique()),
        default=sorted(data["department"].unique()),
    )
    selected_status = st.multiselect(
        "Status",
        sorted(data["status"].unique()),
        default=sorted(data["status"].unique()),
    )
    selected_work_model = st.multiselect(
        "Work model",
        sorted(data["work_model"].unique()),
        default=sorted(data["work_model"].unique()),
    )
    selected_source = st.multiselect(
        "Hiring source",
        sorted(data["hiring_source"].unique()),
        default=sorted(data["hiring_source"].unique()),
    )

filtered = data[
    data["department"].isin(selected_departments)
    & data["status"].isin(selected_status)
    & data["work_model"].isin(selected_work_model)
    & data["hiring_source"].isin(selected_source)
].copy()

summary = calculate_summary_kpis(filtered)

# KPI cards
k1, k2, k3, k4, k5, k6 = st.columns(6)
with k1:
    st.metric("Employees", f"{summary['total_employees']:,}")
with k2:
    st.metric("Active", f"{summary['active_employees']:,}")
with k3:
    st.metric("Attrition", f"{summary['attrition_rate']:.1f}%")
with k4:
    st.metric("Avg Salary", f"${summary['average_salary']:,.0f}")
with k5:
    st.metric("Satisfaction", f"{summary['average_satisfaction']:.2f}/5")
with k6:
    st.metric("Performance", f"{summary['average_performance']:.2f}/5")

st.markdown("---")

overview_tab, department_tab, talent_tab, data_tab = st.tabs(
    ["Overview", "Departments", "Talent Risk", "Data"]
)

with overview_tab:
    left, right = st.columns([1.1, 1])

    with left:
        st.markdown('<div class="section-card"><h3>Department Summary</h3>', unsafe_allow_html=True)
        dept = department_summary(filtered)
        dept["satisfaction_band"] = dept["avg_satisfaction"].apply(satisfaction_label)
        st.dataframe(dept, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)

        fig, ax = plt.subplots(figsize=(8, 4.2))
        ax.bar(dept["department"], dept["employee_count"])
        ax.set_title("Headcount by Department")
        ax.set_xlabel("Department")
        ax.set_ylabel("Employees")
        plt.xticks(rotation=28, ha="right")
        st.pyplot(fig)

    with right:
        st.markdown('<div class="section-card"><h3>Hiring Source Summary</h3>', unsafe_allow_html=True)
        source = hiring_source_summary(filtered)
        st.dataframe(source, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)

        fig2, ax2 = plt.subplots(figsize=(8, 4.2))
        ax2.bar(source["hiring_source"], source["employees_hired"])
        ax2.set_title("Employees by Hiring Source")
        ax2.set_xlabel("Hiring Source")
        ax2.set_ylabel("Employees")
        plt.xticks(rotation=30, ha="right")
        st.pyplot(fig2)

    st.markdown("### Work Model Snapshot")
    model_summary = work_model_summary(filtered)
    st.dataframe(model_summary, use_container_width=True, hide_index=True)

with department_tab:
    st.markdown('<div class="section-card"><h3>Attrition by Department</h3>', unsafe_allow_html=True)
    attrition = attrition_by_department(filtered)
    st.dataframe(attrition, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    fig3, ax3 = plt.subplots(figsize=(9, 4.5))
    ax3.bar(attrition["department"], attrition["attrition_rate"])
    ax3.set_title("Attrition Rate by Department")
    ax3.set_xlabel("Department")
    ax3.set_ylabel("Attrition Rate (%)")
    plt.xticks(rotation=28, ha="right")
    st.pyplot(fig3)

    notes = generate_management_notes(attrition)
    st.markdown("### Management Notes")
    for note in notes:
        st.info(note)

with talent_tab:
    st.markdown('<div class="section-card"><h3>Employees Who May Need Support</h3>', unsafe_allow_html=True)
    risk_df = high_risk_employees(filtered)
    if len(risk_df) == 0:
        st.success("No high-risk employees found for the selected filters.")
    else:
        risk_df["risk_level"] = risk_df.apply(risk_badge, axis=1)
        st.dataframe(risk_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="soft-note">
            <b>How to read this:</b> This is not a final HR decision tool.
            It simply highlights signals that may deserve a manager check-in:
            low satisfaction, lower performance, or unusually high overtime.
        </div>
        """,
        unsafe_allow_html=True,
    )

with data_tab:
    st.markdown("### Filtered Employee Dataset")
    st.dataframe(filtered, use_container_width=True, hide_index=True)

    csv_data = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download filtered CSV",
        data=csv_data,
        file_name="filtered_hr_data.csv",
        mime="text/csv",
    )

    st.markdown("### Data Notes")
    st.write(
        "This project uses generated sample data for portfolio and demonstration purposes. "
        "No real employee information is included."
    )

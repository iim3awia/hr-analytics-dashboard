# HRInsight — HR Analytics Dashboard

A polished **people analytics dashboard** built with **Python, Pandas, Streamlit, and Matplotlib**.

The project is designed for a GitHub portfolio: clean structure, professional UI, realistic sample data, tests, and a subtle personal brand touch through an anime-inspired HRInsight logo.

![HRInsight logo](assets/hrinsight_logo.png)

## Project Summary

HRInsight helps HR and management teams understand workforce trends from a simple employee dataset.

It answers questions like:

- How many employees are active?
- Which departments have the highest attrition?
- Which hiring sources perform best?
- Which employees may need support?
- How do satisfaction, overtime, performance, and retention connect?

## Features

- Executive KPI cards
- Department-level workforce analysis
- Attrition rate by department
- Hiring source comparison
- High-risk employee table
- Filters for department, status, work model, and hiring source
- Professional custom CSS styling
- Downloadable filtered dataset
- Clean modular Python code
- Unit tests with Pytest
- GitHub Actions workflow for automated tests

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Dashboard | Streamlit |
| Data Analysis | Pandas |
| Charts | Matplotlib |
| Testing | Pytest |
| CI | GitHub Actions |

## Project Structure

```text
hr-analytics-dashboard/
├── app.py
├── assets/
│   └── hrinsight_logo.png
├── data/
│   ├── sample_hr_data.csv
│   └── data_dictionary.md
├── src/
│   ├── data_loader.py
│   ├── kpi_calculator.py
│   ├── insight_rules.py
│   └── style.py
├── tests/
│   └── test_kpis.py
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── .streamlit/
│   └── config.toml
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## How to Run Locally

```bash
git clone https://github.com/YOUR-USERNAME/hr-analytics-dashboard.git
cd hr-analytics-dashboard

python -m venv venv
venv\Scripts\activate

python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Run Tests

```bash
python -m pytest
```

## Example Insights

The dashboard can highlight:

- Departments with higher attrition
- Employee groups with low satisfaction and high overtime
- Hiring sources that bring stronger performance
- Areas where management may need to improve retention

## Portfolio Notes

This project is intentionally business-friendly and industry-neutral.  
It can be shown to recruiters, HR leaders, business managers, and technical reviewers.

The small anime-inspired logo adds personality without making the project feel unprofessional.

## Future Improvements

- Add CSV upload support
- Add monthly hiring/exit trend charts
- Add predictive attrition model
- Add PostgreSQL database support
- Deploy on Streamlit Community Cloud
- Add authentication for admin users

## Author

Built as part of a practical software and data analytics portfolio.

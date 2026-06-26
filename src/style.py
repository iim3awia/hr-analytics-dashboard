import streamlit as st


def apply_custom_style() -> None:
    """Apply custom CSS for a cleaner dashboard appearance."""
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(180deg, #f7f9fc 0%, #eef3fb 100%);
        }

        .main > div {
            padding-top: 1.2rem;
        }

        .hero {
            background: linear-gradient(135deg, rgba(48,97,255,0.10), rgba(117,84,255,0.10));
            border: 1px solid rgba(80, 100, 180, 0.12);
            border-radius: 24px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 0.8rem;
            box-shadow: 0 12px 34px rgba(20, 40, 90, 0.06);
        }

        .hero h1 {
            margin: 0;
            color: #162447;
            font-size: 2.1rem;
            letter-spacing: -0.03em;
        }

        .hero .eyebrow {
            margin: 0 0 0.25rem 0;
            color: #5266d6;
            font-weight: 700;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }

        .hero .subtitle {
            margin: 0.35rem 0 0 0;
            color: #5f6b85;
            font-size: 1rem;
        }

        .section-card {
            background: rgba(255,255,255,0.92);
            border-radius: 22px;
            border: 1px solid rgba(38, 54, 96, 0.08);
            padding: 1rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
            margin-bottom: 1rem;
        }

        .section-card h3 {
            color: #172554;
            margin-top: 0.2rem;
        }

        .aiko-note, .soft-note {
            background: linear-gradient(135deg, rgba(44,169,188,0.10), rgba(129,95,255,0.09));
            border-radius: 16px;
            padding: 0.85rem 0.95rem;
            font-size: 0.93rem;
            color: #31415f;
            border: 1px solid rgba(65, 120, 180, 0.10);
            margin: 0.8rem 0 1rem 0;
        }

        div[data-testid="metric-container"] {
            background: white;
            border: 1px solid rgba(38, 54, 96, 0.08);
            padding: 1rem 1rem;
            border-radius: 20px;
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.05);
        }

        div[data-testid="metric-container"] label {
            color: #5f6b85 !important;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffffff 0%, #f3f7ff 100%);
            border-right: 1px solid rgba(38, 54, 96, 0.08);
        }

        hr {
            border: none;
            height: 1px;
            background: rgba(40, 50, 90, 0.10);
            margin: 1.2rem 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

import streamlit as st


def apply_custom_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        .stApp {
            background-color: #FDFBF7;
            color: #1F2937;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        .brand-header {
            background: linear-gradient(135deg, #064E3B 0%, #047857 100%);
            padding: 1.4rem 1.5rem;
            border-radius: 16px;
            border-bottom: 3px solid #C59B27;
            color: #FDFBF7;
            margin-bottom: 1.2rem;
        }
        .brand-title {
            font-size: 1.6rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            color: #FDFBF7;
            margin: 0;
        }
        .brand-subtitle {
            font-size: 0.9rem;
            color: #E5E7EB;
            margin-top: 0.25rem;
        }

        .quran-card {
            background-color: #FFFFFF;
            border: 1px solid #E7E2D8;
            border-right: 4px solid #C59B27;
            border-radius: 14px;
            padding: 1.2rem 1.3rem;
            margin-bottom: 0.9rem;
            box-shadow: 0 2px 8px rgba(6, 78, 59, 0.04);
        }

        .ayah-badge {
            display: inline-block;
            background-color: #ECFDF5;
            color: #064E3B;
            border: 1px solid #C59B27;
            font-weight: 600;
            font-size: 0.8rem;
            padding: 0.15rem 0.65rem;
            border-radius: 999px;
            margin-bottom: 0.6rem;
        }

        .arabic-text {
            font-family: 'Amiri', serif;
            direction: rtl;
            text-align: right;
            font-size: clamp(1.65rem, 4.2vw, 2.25rem);
            line-height: 2.35;
            color: #064E3B;
            margin: 0.5rem 0 0.8rem 0;
            word-spacing: 2px;
        }

        .latin-text {
            font-size: 0.88rem;
            color: #047857;
            font-style: italic;
            margin-bottom: 0.45rem;
        }
        .translation-text {
            font-size: 0.96rem;
            line-height: 1.65;
            color: #374151;
        }

        .highlight-box {
            background-color: #F5F1E8;
            border-left: 4px solid #064E3B;
            border-radius: 12px;
            padding: 1rem 1.2rem;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

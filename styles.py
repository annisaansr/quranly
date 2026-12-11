import streamlit as st


def apply_custom_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        /* Kanvas utama Ivory bersih */
        .stApp {
            background-color: #F8FAF9;
            color: #1E293B;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        /* Top Bar Brand Minimalis */
        .top-brand {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.4rem 0 0.8rem 0;
            border-bottom: 1px solid #E2E8F0;
            margin-bottom: 1rem;
        }
        .brand-logo {
            font-size: 1.35rem;
            font-weight: 700;
            color: #064E3B;
            letter-spacing: 0.06em;
        }
        .brand-dot {
            color: #C59B27;
        }
        .brand-tag {
            font-size: 0.75rem;
            background-color: #E6F4EA;
            color: #065F46;
            padding: 0.25rem 0.65rem;
            border-radius: 999px;
            font-weight: 600;
        }

        /* Hero Card Lanjutkan Membaca (Inspirasi UI 1) */
        .hero-banner {
            background: linear-gradient(135deg, #064E3B 0%, #116A53 65%, #1B8A6B 100%);
            border-radius: 20px;
            padding: 1.35rem 1.45rem;
            color: #FFFFFF;
            box-shadow: 0 10px 24px rgba(6, 78, 59, 0.16);
            border-bottom: 3px solid #C59B27;
            margin-bottom: 0.85rem;
        }
        .hero-pill {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            color: #FDFBF7;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.05em;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            margin-bottom: 0.55rem;
        }
        .hero-surah-title {
            font-size: 1.45rem;
            font-weight: 700;
            margin: 0;
            color: #FFFFFF;
        }
        .hero-surah-arab {
            font-family: 'Amiri', serif;
            font-size: 1.6rem;
            color: #FDE68A;
            float: right;
            line-height: 1.2;
        }
        .hero-meta {
            font-size: 0.85rem;
            color: #D1FAE5;
            margin-top: 0.3rem;
        }

        /* Kartu Ayah of the Day Emerald Penuh (Inspirasi UI 2) */
        .aotd-card {
            background: linear-gradient(160deg, #0D7A5F 0%, #065F46 100%);
            border-radius: 20px;
            padding: 1.4rem;
            color: #FFFFFF;
            box-shadow: 0 8px 20px rgba(13, 122, 95, 0.15);
            margin-bottom: 0.75rem;
        }
        .aotd-label {
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            color: #FDE68A;
            margin-bottom: 0.75rem;
        }
        .aotd-arabic {
            font-family: 'Amiri', serif;
            direction: rtl;
            text-align: right;
            font-size: clamp(1.55rem, 4vw, 2.05rem);
            line-height: 2.25;
            color: #FFFFFF;
            margin-bottom: 0.75rem;
        }
        .aotd-trans {
            font-size: 0.92rem;
            line-height: 1.6;
            color: #ECFDF5;
            font-style: italic;
        }
        .aotd-ref {
            margin-top: 0.75rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: #FDE68A;
        }

        /* Kartu Surah Minimalis dengan Badge Nomor Mint (Inspirasi UI 2) */
        .surah-card-box {
            background-color: #FFFFFF;
            border: 1px solid #E6ECE8;
            border-radius: 16px;
            padding: 0.95rem 1.05rem;
            margin-bottom: 0.55rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        .surah-left {
            display: flex;
            align-items: center;
            gap: 0.85rem;
        }
        .mint-badge {
            background-color: #E6F4EA;
            color: #065F46;
            font-weight: 700;
            font-size: 0.82rem;
            min-width: 34px;
            height: 34px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .surah-latin {
            font-weight: 700;
            font-size: 0.96rem;
            color: #0F172A;
            margin: 0;
        }
        .surah-sub {
            font-size: 0.78rem;
            color: #64748B;
            margin-top: 0.1rem;
        }
        .surah-arab-name {
            font-family: 'Amiri', serif;
            font-size: 1.35rem;
            color: #064E3B;
            font-weight: 700;
        }

        /* Kartu Ayat Reader (Mode Per Ayat) */
        .quran-card {
            background-color: #FFFFFF;
            border: 1px solid #E7E2D8;
            border-right: 4px solid #C59B27;
            border-radius: 16px;
            padding: 1.2rem 1.3rem;
            margin-bottom: 0.7rem;
            box-shadow: 0 2px 8px rgba(6, 78, 59, 0.04);
        }
        .ayah-badge {
            display: inline-block;
            background-color: #E6F4EA;
            color: #064E3B;
            border: 1px solid #C59B27;
            font-weight: 600;
            font-size: 0.78rem;
            padding: 0.15rem 0.65rem;
            border-radius: 999px;
            margin-bottom: 0.55rem;
        }
        .arabic-text {
            font-family: 'Amiri', serif;
            direction: rtl;
            text-align: right;
            font-size: clamp(1.65rem, 4.2vw, 2.25rem);
            line-height: 2.35;
            color: #064E3B;
            margin: 0.45rem 0 0.75rem 0;
            word-spacing: 2px;
        }
        .latin-text {
            font-size: 0.86rem;
            color: #047857;
            font-style: italic;
            margin-bottom: 0.45rem;
        }
        .translation-text {
            font-size: 0.95rem;
            line-height: 1.65;
            color: #334155;
        }

        /* Halaman Mushaf Klasik Modern (Inspirasi UI 1 Kanan) */
        .mushaf-page {
            background-color: #FCF9F2;
            border: 1.5px solid #DFD3B9;
            border-radius: 20px;
            padding: 1.5rem 1.35rem;
            box-shadow: 0 6px 20px rgba(139, 115, 68, 0.08);
            margin-bottom: 1rem;
        }
        .mushaf-header-frame {
            text-align: center;
            border-top: 2px solid #C59B27;
            border-bottom: 2px solid #C59B27;
            background-color: #F5EFE0;
            border-radius: 12px;
            padding: 0.65rem 1rem;
            margin-bottom: 1.1rem;
        }
        .mushaf-surah-title {
            font-family: 'Amiri', serif;
            font-size: 1.65rem;
            font-weight: 700;
            color: #064E3B;
            margin: 0;
        }
        .mushaf-bismillah {
            font-family: 'Amiri', serif;
            text-align: center;
            font-size: 1.55rem;
            color: #1E293B;
            margin-bottom: 1rem;
        }
        .mushaf-body {
            font-family: 'Amiri', serif;
            direction: rtl;
            text-align: justify;
            font-size: clamp(1.6rem, 4.3vw, 2.15rem);
            line-height: 2.55;
            color: #1E293B;
            word-spacing: 3px;
        }
        .mushaf-ayah-marker {
            color: #065F46;
            font-size: 0.92em;
            padding: 0 4px;
            white-space: nowrap;
        }
        .mushaf-footer {
            margin-top: 1.2rem;
            padding-top: 0.7rem;
            border-top: 1px solid #E5DCC8;
            display: flex;
            justify-content: space-between;
            font-size: 0.78rem;
            color: #78716C;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

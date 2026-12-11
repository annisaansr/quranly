import requests
import streamlit as st

BASE_URL = "https://equran.id/api/v2"

QARI_OPTIONS = {
    "Syekh Misyari Rasyid Al-Afasy": "05",
    "Syekh Abdurrahman As-Sudais": "03",
    "Syekh Abdullah Al-Juhany": "01",
    "Syekh Abdul Muhsin Al-Qasim": "02",
    "Syekh Ibrahim Al-Dossari": "04",
    "Syekh Yasser Al-Dosari": "06",
}


@st.cache_data(ttl=86400, show_spinner="Memuat daftar 114 surah...")
def fetch_all_surahs():
    try:
        res = requests.get(f"{BASE_URL}/surat", timeout=15)
        res.raise_for_status()
        return res.json().get("data", [])
    except requests.RequestException:
        return []


@st.cache_data(ttl=86400, show_spinner="Membuka surah...")
def fetch_surah_detail(surah_no: int):
    try:
        res = requests.get(f"{BASE_URL}/surat/{surah_no}", timeout=15)
        res.raise_for_status()
        return res.json().get("data", None)
    except requests.RequestException:
        return None


@st.cache_data(ttl=86400, show_spinner="Memuat tafsir Kemenag...")
def fetch_surah_tafsir(surah_no: int) -> dict:
    try:
        res = requests.get(f"{BASE_URL}/tafsir/{surah_no}", timeout=15)
        res.raise_for_status()
        tafsir_list = res.json().get("data", {}).get("tafsir", [])
        return {item["ayat"]: item["teks"] for item in tafsir_list}
    except requests.RequestException:
        return {}

import requests
import streamlit as st

BASE_URL = "https://equran.id/api/v2"


@st.cache_data(ttl=86400, show_spinner="Memuat daftar 114 surah...")
def fetch_all_surahs():
    try:
        res = requests.get(f"{BASE_URL}/surat", timeout=15)
        res.raise_for_status()
        payload = res.json()
        return payload.get("data", [])
    except requests.RequestException:
        return []


@st.cache_data(ttl=86400, show_spinner="Membuka surah...")
def fetch_surah_detail(surah_no: int):
    try:
        res = requests.get(f"{BASE_URL}/surat/{surah_no}", timeout=15)
        res.raise_for_status()
        payload = res.json()
        return payload.get("data", None)
    except requests.RequestException:
        return None

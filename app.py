from datetime import date
import streamlit as st

from database import (
    get_bookmarks,
    get_progress,
    init_db,
    is_bookmarked,
    save_progress,
    toggle_bookmark,
)
from quran_api import fetch_all_surahs, fetch_surah_detail
from styles import apply_custom_styles

st.set_page_config(
    page_title="QURANLY — Al-Qur'an Digital",
    page_icon="📖",
    layout="centered",
)

init_db()
apply_custom_styles()

if "selected_surah" not in st.session_state:
    st.session_state.selected_surah = 1
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Beranda"

CURATED_VERSES = [
    (94, 5, "Al-Insyirah"),
    (2, 286, "Al-Baqarah"),
    (13, 28, "Ar-Ra'd"),
    (65, 3, "At-Talaq"),
    (3, 139, "Ali 'Imran"),
]

st.markdown(
    """
    <div class="brand-header">
        <div class="brand-title">QURANLY</div>
        <div class="brand-subtitle">Tenang membaca, mudah memahami — Sumber Kemenag RI</div>
    </div>
    """,
    unsafe_allow_html=True,
)

nav = st.radio(
    "Navigasi",
    ["Beranda", "114 Surah", "Baca Al-Qur'an", "Bookmark"],
    index=["Beranda", "114 Surah", "Baca Al-Qur'an", "Bookmark"].index(st.session_state.active_tab),
    horizontal=True,
    label_visibility="collapsed",
)
if nav != st.session_state.active_tab:
    st.session_state.active_tab = nav
    st.rerun()

st.write("")

# ==========================================
# TAB 1: BERANDA (DASHBOARD)
# ==========================================
if st.session_state.active_tab == "Beranda":
    progress = get_progress()
    st.subheader("Terakhir Dibaca")
    if progress:
        st.markdown(
            f"""
            <div class="highlight-box">
                <strong>QS. {progress['surah_name']} : Ayat {progress['ayah_no']}</strong><br/>
                <small>Disimpan pada {progress['updated_at']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Lanjutkan Membaca", use_container_width=True, type="primary"):
            st.session_state.selected_surah = progress["surah_no"]
            st.session_state.active_tab = "Baca Al-Qur'an"
            st.rerun()
    else:
        st.info("Belum ada riwayat bacaan. Mulai dari Surah Al-Fatihah atau pilih surah di tab 114 Surah.")

    st.divider()
    st.subheader("Ayat Pilihan Hari Ini")

    idx = date.today().toordinal() % len(CURATED_VERSES)
    s_no, a_no, _ = CURATED_VERSES[idx]
    surah_data = fetch_surah_detail(s_no)

    if surah_data and len(surah_data.get("ayat", [])) >= a_no:
        ayat_obj = surah_data["ayat"][a_no - 1]
        st.markdown(
            f"""
            <div class="quran-card">
                <span class="ayah-badge">QS. {surah_data['namaLatin']} : {a_no}</span>
                <div class="arabic-text">{ayat_obj['teksArab']}</div>
                <div class="translation-text">"{ayat_obj['teksIndonesia']}"</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Buka Surah Ini", use_container_width=True):
            st.session_state.selected_surah = s_no
            st.session_state.active_tab = "Baca Al-Qur'an"
            st.rerun()
    else:
        st.warning("Gagal memuat ayat pilihan. Periksa koneksi internet kamu.")

# ==========================================
# TAB 2: DAFTAR 114 SURAH
# ==========================================
elif st.session_state.active_tab == "114 Surah":
    surahs = fetch_all_surahs()
    if not surahs:
        st.error("Tidak dapat mengambil daftar surah. Coba muat ulang halaman.")
    else:
        keyword = st.text_input("Cari nama surah atau arti (contoh: Al-Kahfi, Pembukaan, 18)")
        filtered = [
            s
            for s in surahs
            if keyword.strip().lower() in s["namaLatin"].lower()
            or keyword.strip().lower() in s["arti"].lower()
            or keyword.strip() == str(s["nomor"])
        ]

        st.caption(f"Menampilkan {len(filtered)} dari 114 surah")
        for s in filtered:
            col1, col2 = st.columns([4, 1.5])
            with col1:
                st.markdown(
                    f"**{s['nomor']}. {s['namaLatin']}** ({s['nama']})  \n"
                    f"<small>{s['arti']} • {s['tempatTurun']} • {s['jumlahAyat']} Ayat</small>",
                    unsafe_allow_html=True,
                )
            with col2:
                if st.button("Baca", key=f"open_{s['nomor']}", use_container_width=True):
                    st.session_state.selected_surah = s["nomor"]
                    st.session_state.active_tab = "Baca Al-Qur'an"
                    st.rerun()
            st.markdown("<hr style='margin: 0.4rem 0; border-color: #EDE8DE;'>", unsafe_allow_html=True)

# ==========================================
# TAB 3: QURAN READER
# ==========================================
elif st.session_state.active_tab == "Baca Al-Qur'an":
    surahs = fetch_all_surahs()
    surah_options = {f"{s['nomor']}. {s['namaLatin']} ({s['arti']})": s["nomor"] for s in surahs}

    if surah_options:
        labels = list(surah_options.keys())
        default_idx = max(0, st.session_state.selected_surah - 1)
        chosen_label = st.selectbox("Pilih Surah", labels, index=default_idx)
        st.session_state.selected_surah = surah_options[chosen_label]

    detail = fetch_surah_detail(st.session_state.selected_surah)
    if not detail:
        st.error("Gagal memuat isi surah. Periksa koneksi internet kamu.")
    else:
        st.markdown(
            f"""
            <div class="highlight-box">
                <h3 style="margin:0; color:#064E3B;">{detail['namaLatin']} — {detail['nama']}</h3>
                <small>{detail['arti']} • {detail['tempatTurun']} • {detail['jumlahAyat']} Ayat</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

        audio_full = detail.get("audioFull", {}).get("05")
        if audio_full:
            st.caption("Murottal Surah Lengkap (Syekh Misyari Rasyid Al-Afasy)")
            st.audio(audio_full)

        show_latin = st.toggle("Tampilkan bacaan Latin", value=False)

        if detail["nomor"] not in (1, 9):
            st.markdown(
                '<div class="arabic-text" style="text-align:center;">بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ</div>',
                unsafe_allow_html=True,
            )

        for ayat in detail.get("ayat", []):
            a_no = ayat["nomorAyat"]
            bookmarked = is_bookmarked(detail["nomor"], a_no)
            latin_html = f'<div class="latin-text">{ayat["teksLatin"]}</div>' if show_latin else ""

            st.markdown(
                f"""
                <div class="quran-card">
                    <span class="ayah-badge">Ayat {a_no}</span>
                    <div class="arabic-text">{ayat['teksArab']}</div>
                    {latin_html}
                    <div class="translation-text">{ayat['teksIndonesia']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            c1, c2 = st.columns(2)
            with c1:
                bm_label = "Tersimpan" if bookmarked else "Bookmark"
                if st.button(bm_label, key=f"bm_{detail['nomor']}_{a_no}", use_container_width=True):
                    added = toggle_bookmark(
                        detail["nomor"],
                        detail["namaLatin"],
                        a_no,
                        ayat["teksArab"],
                        ayat["teksIndonesia"],
                    )
                    st.toast("Ayat disimpan ke bookmark" if added else "Bookmark dihapus")
                    st.rerun()
            with c2:
                if st.button("Tandai Terakhir Baca", key=f"prog_{detail['nomor']}_{a_no}", use_container_width=True):
                    save_progress(detail["nomor"], detail["namaLatin"], a_no)
                    st.toast(f"Progress disimpan: QS. {detail['namaLatin']} ayat {a_no}")

# ==========================================
# TAB 4: BOOKMARK
# ==========================================
elif st.session_state.active_tab == "Bookmark":
    st.subheader("Ayat Tersimpan")
    items = get_bookmarks()
    if not items:
        st.info("Belum ada ayat yang di-bookmark. Buka menu Baca Al-Qur'an untuk menyimpan ayat favoritmu.")
    else:
        for item in items:
            st.markdown(
                f"""
                <div class="quran-card">
                    <span class="ayah-badge">QS. {item['surah_name']} : {item['ayah_no']} • {item['created_at']}</span>
                    <div class="arabic-text">{item['teks_arab']}</div>
                    <div class="translation-text">{item['terjemahan']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Hapus Bookmark", key=f"del_{item['surah_no']}_{item['ayah_no']}"):
                toggle_bookmark(
                    item["surah_no"],
                    item["surah_name"],
                    item["ayah_no"],
                    item["teks_arab"],
                    item["terjemahan"],
                )
                st.rerun()

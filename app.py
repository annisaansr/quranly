import math
from datetime import date
import streamlit as st

from database import (
    add_tilawah_count,
    get_bookmarks,
    get_daily_tilawah,
    get_favorite_surahs,
    get_progress,
    init_db,
    is_bookmarked,
    save_progress,
    set_daily_target,
    toggle_bookmark,
    toggle_favorite_surah,
)
from quran_api import QARI_OPTIONS, fetch_all_surahs, fetch_surah_detail, fetch_surah_tafsir
from styles import apply_custom_styles

st.set_page_config(
    page_title="QURANLY — Al-Qur'an Digital",
    page_icon="📖",
    layout="centered",
)

init_db()
apply_custom_styles()


def to_arabic_numeral(n: int) -> str:
    arabic_digits = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
    return str(n).translate(arabic_digits)


# Inisialisasi Profil Ringan Multi-User (via URL ?u=Nama atau input langsung)
query_user = st.query_params.get("u", "").strip()
if "username" not in st.session_state:
    st.session_state.username = query_user if query_user else "Sahabat"
if "selected_surah" not in st.session_state:
    st.session_state.selected_surah = 1
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Beranda"
if "aotd_offset" not in st.session_state:
    st.session_state.aotd_offset = 0
if "surah_page" not in st.session_state:
    st.session_state.surah_page = 1

user_id = st.session_state.username.lower().strip() or "sahabat"

CURATED_VERSES = [
    (94, 5),
    (2, 286),
    (13, 28),
    (65, 3),
    (3, 139),
    (55, 13),
    (2, 152),
    (39, 53),
]

# Top Header & Kartu Profil Sapaan (Inspirasi UI 2)
st.markdown(
    """
    <div class="top-brand">
        <div class="brand-logo">QURANLY<span class="brand-dot">.</span></div>
        <div class="brand-tag">Kemenag RI</div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander(f"Salam, {st.session_state.username}  —  Ganti / Simpan Profil", expanded=False):
    st.caption("Masukkan nama panggilanmu agar bookmark, favorit, dan target tilawah terpisah dari temanmu.")
    c_u1, c_u2 = st.columns([3, 1.3])
    with c_u1:
        new_name = st.text_input(
            "Nama Panggilan",
            value=st.session_state.username,
            label_visibility="collapsed",
            placeholder="Contoh: Annisa",
        )
    with c_u2:
        if st.button("Simpan", use_container_width=True, type="primary"):
            clean = new_name.strip()[:24] or "Sahabat"
            st.session_state.username = clean
            st.query_params["u"] = clean
            st.rerun()

# Navigasi Horizontal Ramah HP
tabs = ["Beranda", "114 Surah", "Baca Al-Qur'an", "Bookmark"]
nav = st.radio(
    "Navigasi",
    tabs,
    index=tabs.index(st.session_state.active_tab),
    horizontal=True,
    label_visibility="collapsed",
)
if nav != st.session_state.active_tab:
    st.session_state.active_tab = nav
    st.rerun()

st.write("")

# ==========================================
# TAB 1: BERANDA (HERO BANNER + TARGET + AYAH OF THE DAY)
# ==========================================
if st.session_state.active_tab == "Beranda":
    progress = get_progress(user_id)

    # 1. Hero Card Lanjutkan Membaca (Inspirasi UI 1)
    if progress:
        st.markdown(
            f"""
            <div class="hero-banner">
                <span class="hero-pill">TERAKHIR DIBACA</span>
                <span class="hero-surah-arab">{progress['surah_arab']}</span>
                <div class="hero-surah-title">QS. {progress['surah_name']}</div>
                <div class="hero-meta">Ayat {progress['ayah_no']} • Disimpan {progress['updated_at']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Lanjutkan Membaca →", use_container_width=True, type="primary"):
            st.session_state.selected_surah = progress["surah_no"]
            st.session_state.active_tab = "Baca Al-Qur'an"
            st.rerun()
    else:
        st.markdown(
            """
            <div class="hero-banner">
                <span class="hero-pill">MULAI TILAWAH</span>
                <span class="hero-surah-arab">الفاتحة</span>
                <div class="hero-surah-title">QS. Al-Fatihah</div>
                <div class="hero-meta">Pembukaan • 7 Ayat • Mulai perjalanan tilawahmu hari ini</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Mulai Baca Al-Fatihah →", use_container_width=True, type="primary"):
            st.session_state.selected_surah = 1
            st.session_state.active_tab = "Baca Al-Qur'an"
            st.rerun()

    st.write("")

    # 2. Target Tilawah Harian
    tilawah = get_daily_tilawah(user_id)
    dibaca = tilawah["ayat_dibaca"]
    target = tilawah["target_harian"]
    ratio = min(1.0, dibaca / max(1, target))

    st.markdown(f"**Target Tilawah Hari Ini:** `{dibaca} / {target} ayat` ({int(ratio * 100)}%)")
    st.progress(ratio)

    with st.expander("Atur Target Harian & Tambah Manual"):
        t_col1, t_col2 = st.columns([2, 1.2])
        with t_col1:
            new_target = st.number_input("Target ayat per hari", min_value=1, max_value=500, value=target, step=5)
        with t_col2:
            st.write("")
            st.write("")
            if st.button("Simpan Target", use_container_width=True):
                set_daily_target(user_id, int(new_target))
                st.toast("Target tilawah diperbarui")
                st.rerun()

        b_col1, b_col2 = st.columns(2)
        with b_col1:
            if st.button("+5 Ayat Dibaca", use_container_width=True):
                add_tilawah_count(user_id, 5)
                st.rerun()
        with b_col2:
            if st.button("Reset Hari Ini", use_container_width=True):
                add_tilawah_count(user_id, -dibaca)
                st.rerun()

    st.write("")

    # 3. Ayah of the Day (Inspirasi UI 2)
    idx = (date.today().toordinal() + st.session_state.aotd_offset) % len(CURATED_VERSES)
    s_no, a_no = CURATED_VERSES[idx]
    surah_data = fetch_surah_detail(s_no)

    if surah_data and len(surah_data.get("ayat", [])) >= a_no:
        ayat_obj = surah_data["ayat"][a_no - 1]
        st.markdown(
            f"""
            <div class="aotd-card">
                <div class="aotd-label">AYAH OF THE DAY</div>
                <div class="aotd-arabic">{ayat_obj['teksArab']}</div>
                <div class="aotd-trans">"{ayat_obj['teksIndonesia']}"</div>
                <div class="aotd-ref">QS. {surah_data['namaLatin']} : Ayat {a_no}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c_a1, c_a2 = st.columns(2)
        with c_a1:
            if st.button("Buka Surah Ini", use_container_width=True):
                st.session_state.selected_surah = s_no
                st.session_state.active_tab = "Baca Al-Qur'an"
                st.rerun()
        with c_a2:
            if st.button("Ayat Berikutnya →", use_container_width=True):
                st.session_state.aotd_offset += 1
                st.rerun()

# ==========================================
# TAB 2: DAFTAR 114 SURAH (SORTIR + BADGE MINT + FAVORIT)
# ==========================================
elif st.session_state.active_tab == "114 Surah":
    surahs = fetch_all_surahs()
    if not surahs:
        st.error("Gagal memuat daftar surah. Periksa koneksi internet kamu.")
    else:
        fav_set = get_favorite_surahs(user_id)

        keyword = st.text_input(
            "Cari surah",
            placeholder="Cari nama surah, arti, atau nomor (contoh: Al-Kahfi, 18)...",
            label_visibility="collapsed",
        )

        sort_mode = st.radio(
            "Urutkan",
            ["Urutan Mushaf", "Alfabet A-Z", "Jumlah Ayat", "Favorit ♥"],
            horizontal=True,
            label_visibility="collapsed",
        )

        filtered = [
            s
            for s in surahs
            if keyword.strip().lower() in s["namaLatin"].lower()
            or keyword.strip().lower() in s["arti"].lower()
            or keyword.strip() == str(s["nomor"])
        ]

        if sort_mode == "Alfabet A-Z":
            filtered.sort(key=lambda x: x["namaLatin"])
        elif sort_mode == "Jumlah Ayat":
            filtered.sort(key=lambda x: x["jumlahAyat"], reverse=True)
        elif sort_mode == "Favorit ♥":
            filtered = [s for s in filtered if s["nomor"] in fav_set]

        total_items = len(filtered)
        if total_items == 0:
            st.info("Tidak ada surah yang cocok dengan filter saat ini.")
        else:
            # Paginasi 20 surah per halaman agar super ringan di HP Android
            per_page = 20
            total_pages = max(1, math.ceil(total_items / per_page))
            if st.session_state.surah_page > total_pages:
                st.session_state.surah_page = 1

            start_idx = (st.session_state.surah_page - 1) * per_page
            page_items = filtered[start_idx : start_idx + per_page] if not keyword.strip() else filtered

            st.caption(f"Menampilkan {len(page_items)} dari {total_items} surah")

            for s in page_items:
                is_fav = s["nomor"] in fav_set
                st.markdown(
                    f"""
                    <div class="surah-card-box">
                        <div class="surah-left">
                            <div class="mint-badge">{s['nomor']}</div>
                            <div>
                                <div class="surah-latin">{s['namaLatin']}</div>
                                <div class="surah-sub">{s['arti']} • {s['jumlahAyat']} Ayat</div>
                            </div>
                        </div>
                        <div class="surah-arab-name">{s['nama']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                col_b1, col_b2 = st.columns([3, 1.2])
                with col_b1:
                    if st.button("Baca Surah", key=f"read_{s['nomor']}", use_container_width=True):
                        st.session_state.selected_surah = s["nomor"]
                        st.session_state.active_tab = "Baca Al-Qur'an"
                        st.rerun()
                with col_b2:
                    fav_icon = "♥ Favorit" if is_fav else "♡ Suka"
                    if st.button(fav_icon, key=f"fav_{s['nomor']}", use_container_width=True):
                        toggle_favorite_surah(user_id, s["nomor"])
                        st.rerun()

            if not keyword.strip() and total_pages > 1:
                st.write("")
                p1, p2, p3 = st.columns([1.2, 1.6, 1.2])
                with p1:
                    if st.button("← Sebelumnya", disabled=(st.session_state.surah_page <= 1), use_container_width=True):
                        st.session_state.surah_page -= 1
                        st.rerun()
                with p2:
                    st.markdown(
                        f"<div style='text-align:center; padding-top:0.4rem; font-size:0.85rem; color:#475569;'>"
                        f"Hal {st.session_state.surah_page} / {total_pages}</div>",
                        unsafe_allow_html=True,
                    )
                with p3:
                    if st.button("Berikutnya →", disabled=(st.session_state.surah_page >= total_pages), use_container_width=True):
                        st.session_state.surah_page += 1
                        st.rerun()

# ==========================================
# TAB 3: QURAN READER (MODE PER AYAT & MODE MUSHAF + TAFSIR)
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
        # Kontrol Audio & Mode Tampilan
        with st.expander("Pengaturan Baca & Audio Murottal", expanded=True):
            reader_mode = st.radio(
                "Mode Tampilan",
                ["Mode Per Ayat (Terjemahan & Tafsir)", "Mode Mushaf (Halaman Arab)"],
                horizontal=True,
            )
            qari_name = st.selectbox("Pilih Qari Murottal", list(QARI_OPTIONS.keys()))
            qari_code = QARI_OPTIONS[qari_name]
            audio_full = detail.get("audioFull", {}).get(qari_code)
            if audio_full:
                st.audio(audio_full)

        # --- MODE MUSHAF (Inspirasi UI 1 Kanan) ---
        if reader_mode == "Mode Mushaf (Halaman Arab)":
            bismillah_html = (
                '<div class="mushaf-bismillah">بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ</div>'
                if detail["nomor"] not in (1, 9)
                else ""
            )

            verses_inline = []
            for ayat in detail.get("ayat", []):
                a_no = ayat["nomorAyat"]
                ar_num = to_arabic_numeral(a_no)
                verses_inline.append(f"{ayat['teksArab']} <span class='mushaf-ayah-marker'>۝{ar_num}</span>")

            combined_mushaf = " ".join(verses_inline)

            st.markdown(
                f"""
                <div class="mushaf-page">
                    <div class="mushaf-header-frame">
                        <div class="mushaf-surah-title">سورة {detail['nama']}</div>
                    </div>
                    {bismillah_html}
                    <div class="mushaf-body">{combined_mushaf}</div>
                    <div class="mushaf-footer">
                        <span>QS. {detail['namaLatin']}</span>
                        <span>{detail['tempatTurun']} • {detail['jumlahAyat']} Ayat</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                f"Selesai Baca Surah Ini (+{detail['jumlahAyat']} Ayat ke Target Harian)",
                use_container_width=True,
                type="primary",
            ):
                save_progress(
                    user_id,
                    detail["nomor"],
                    detail["namaLatin"],
                    detail["nama"],
                    detail["jumlahAyat"],
                )
                add_tilawah_count(user_id, detail["jumlahAyat"])
                st.toast(f"Alhamdulillah! +{detail['jumlahAyat']} ayat ditambahkan ke tilawah hari ini.")
                st.rerun()

        # --- MODE PER AYAT (Terjemahan + Tafsir Kemenag) ---
        else:
            c_opt1, c_opt2 = st.columns(2)
            with c_opt1:
                show_latin = st.toggle("Bacaan Latin", value=False)
            with c_opt2:
                show_tafsir = st.toggle("Tafsir Kemenag", value=False)

            tafsir_map = fetch_surah_tafsir(detail["nomor"]) if show_tafsir else {}

            if detail["nomor"] not in (1, 9):
                st.markdown(
                    '<div class="arabic-text" style="text-align:center;">بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ</div>',
                    unsafe_allow_html=True,
                )

            for ayat in detail.get("ayat", []):
                a_no = ayat["nomorAyat"]
                bookmarked = is_bookmarked(user_id, detail["nomor"], a_no)
                latin_html = f'<div class="latin-text">{ayat["teksLatin"]}</div>' if show_latin else ""

                st.markdown(
                    f"""
                    <div class="quran-card">
                        <span class="ayah-badge">QS. {detail['namaLatin']} : {a_no}</span>
                        <div class="arabic-text">{ayat['teksArab']}</div>
                        {latin_html}
                        <div class="translation-text">{ayat['teksIndonesia']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if show_tafsir and a_no in tafsir_map:
                    with st.expander(f"Tafsir Kemenag — Ayat {a_no}"):
                        st.write(tafsir_map[a_no])

                c1, c2 = st.columns(2)
                with c1:
                    bm_label = "★ Tersimpan" if bookmarked else "☆ Bookmark"
                    if st.button(bm_label, key=f"bm_{detail['nomor']}_{a_no}", use_container_width=True):
                        added = toggle_bookmark(
                            user_id,
                            detail["nomor"],
                            detail["namaLatin"],
                            a_no,
                            ayat["teksArab"],
                            ayat["teksIndonesia"],
                        )
                        st.toast("Ayat disimpan ke bookmark" if added else "Bookmark dihapus")
                        st.rerun()
                with c2:
                    if st.button("Tandai Dibaca (+1)", key=f"prog_{detail['nomor']}_{a_no}", use_container_width=True):
                        save_progress(user_id, detail["nomor"], detail["namaLatin"], detail["nama"], a_no)
                        add_tilawah_count(user_id, 1)
                        st.toast(f"Tersimpan: QS. {detail['namaLatin']} ayat {a_no} (+1 tilawah)")

# ==========================================
# TAB 4: BOOKMARK
# ==========================================
elif st.session_state.active_tab == "Bookmark":
    st.subheader(f"Ayat Tersimpan — {st.session_state.username}")
    items = get_bookmarks(user_id)
    if not items:
        st.info("Belum ada ayat yang di-bookmark di profil ini.")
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
                    user_id,
                    item["surah_no"],
                    item["surah_name"],
                    item["ayah_no"],
                    item["teks_arab"],
                    item["terjemahan"],
                )
                st.rerun()

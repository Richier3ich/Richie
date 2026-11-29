"""
Website Portofolio Pribadi dengan Streamlit
Jalankan dengan: streamlit run app.py
Edit bagian DATA di bawah ini dengan informasi kamu sendiri.
"""

import os
import streamlit as st

# ======================= DATA (EDIT DI SINI) =======================
PROFIL = {
    "nama": "Nama Kamu",
    "profesi": "Python Developer | Data Enthusiast",
    "tentang": (
        "Halo! Saya seorang developer yang suka membangun aplikasi dan "
        "menganalisis data menggunakan Python. Saya senang belajar hal baru "
        "dan menyelesaikan masalah nyata lewat kode."
    ),
    "lokasi": "Batam, Indonesia",
    "email": "emailkamu@gmail.com",
    "github": "https://github.com/username",
    "linkedin": "https://linkedin.com/in/username",
    "foto": "foto.jpg",  # taruh file foto di folder yang sama (opsional)
}

SKILL = {
    "Python": 90,
    "SQL": 75,
    "Pandas & NumPy": 80,
    "Streamlit / Flask": 70,
    "Git & GitHub": 75,
}

PROYEK = [
    {
        "judul": "Aplikasi Manajemen Keuangan",
        "deskripsi": "Aplikasi untuk mencatat pemasukan dan pengeluaran harian dengan grafik ringkasan bulanan.",
        "tech": ["Python", "Streamlit", "Pandas"],
        "link": "https://github.com/username/keuangan",
    },
    {
        "judul": "Web Scraper Harga Produk",
        "deskripsi": "Skrip otomatis untuk mengambil dan membandingkan harga produk dari beberapa toko online.",
        "tech": ["Python", "BeautifulSoup", "Requests"],
        "link": "https://github.com/username/scraper",
    },
    {
        "judul": "Dashboard Analisis Penjualan",
        "deskripsi": "Dashboard interaktif untuk memvisualisasikan tren penjualan dan produk terlaris.",
        "tech": ["Python", "Plotly", "Pandas"],
        "link": "https://github.com/username/dashboard",
    },
]

PENGALAMAN = [
    {
        "periode": "2024 - Sekarang",
        "posisi": "Junior Python Developer",
        "tempat": "Nama Perusahaan",
        "detail": "Mengembangkan alat otomasi dan laporan data untuk tim internal.",
    },
    {
        "periode": "2022 - 2024",
        "posisi": "Mahasiswa / Freelancer",
        "tempat": "Nama Kampus",
        "detail": "Mengerjakan berbagai proyek kecil dan belajar pengembangan web.",
    },
]
# ===================================================================

st.set_page_config(page_title=f"Portofolio {PROFIL['nama']}", page_icon="💼", layout="wide")

# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:
    if os.path.exists(PROFIL["foto"]):
        st.image(PROFIL["foto"], use_container_width=True)
    st.title(PROFIL["nama"])
    st.caption(PROFIL["profesi"])
    st.write(f"📍 {PROFIL['lokasi']}")
    st.divider()
    st.link_button("GitHub", PROFIL["github"], use_container_width=True)
    st.link_button("LinkedIn", PROFIL["linkedin"], use_container_width=True)

# ----------------------------- HEADER ------------------------------
st.title(f"Hai, saya {PROFIL['nama']} 👋")
st.subheader(PROFIL["profesi"])

tab_tentang, tab_skill, tab_proyek, tab_pengalaman, tab_kontak = st.tabs(
    ["Tentang", "Skill", "Proyek", "Pengalaman", "Kontak"]
)

# ----------------------------- TENTANG -----------------------------
with tab_tentang:
    st.write(PROFIL["tentang"])
    c1, c2, c3 = st.columns(3)
    c1.metric("Proyek", len(PROYEK))
    c2.metric("Skill", len(SKILL))
    c3.metric("Pengalaman", f"{len(PENGALAMAN)} posisi")

# ------------------------------ SKILL ------------------------------
with tab_skill:
    for nama_skill, level in SKILL.items():
        st.write(f"**{nama_skill}** — {level}%")
        st.progress(level / 100)

# ------------------------------ PROYEK -----------------------------
with tab_proyek:
    kolom = st.columns(2)
    for i, p in enumerate(PROYEK):
        with kolom[i % 2].container(border=True):
            st.subheader(p["judul"])
            st.write(p["deskripsi"])
            st.caption(" • ".join(p["tech"]))
            st.link_button("Lihat Proyek", p["link"])

# ---------------------------- PENGALAMAN ---------------------------
with tab_pengalaman:
    for e in PENGALAMAN:
        with st.container(border=True):
            st.markdown(f"**{e['posisi']}** — {e['tempat']}")
            st.caption(e["periode"])
            st.write(e["detail"])

# ------------------------------ KONTAK -----------------------------
with tab_kontak:
    st.write(f"📧 **Email:** {PROFIL['email']}")
    st.write("Atau kirim pesan lewat formulir berikut:")
    with st.form("form_kontak", clear_on_submit=True):
        nama = st.text_input("Nama")
        email = st.text_input("Email")
        pesan = st.text_area("Pesan")
        kirim = st.form_submit_button("Kirim")
        if kirim:
            if nama and email and pesan:
                # Di sini kamu bisa menyimpan pesan ke file/database atau kirim email.
                st.success(f"Terima kasih, {nama}! Pesanmu sudah diterima.")
            else:
                st.warning("Mohon lengkapi semua kolom.")

st.divider()
st.caption(f"© 2026 {PROFIL['nama']} • Dibuat dengan Python & Streamlit")

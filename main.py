import streamlit as st
from services.database import Database
from services.kendaraan_repo import KendaraanRepo
from services.penyewa_repo import PenyewaRepo
from services.sewa_repo import SewaRepo
from ui.halaman import halaman_kendaraan, halaman_penyewa, halaman_sewa

st.set_page_config(page_title="Aplikasi Rental Kendaraan", page_icon="🚗")

db = Database()
k_repo = KendaraanRepo(db)
p_repo = PenyewaRepo(db)
s_repo = SewaRepo(db)

menu = st.sidebar.radio(
    "Menu Navigasi",
    ["Kendaraan", "Penyewa", "Transaksi Sewa"],
)

if menu == "Kendaraan":
    halaman_kendaraan(k_repo)
elif menu == "Penyewa":
    halaman_penyewa(p_repo)
elif menu == "Transaksi Sewa":
    halaman_sewa(k_repo, p_repo, s_repo)
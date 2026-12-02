import streamlit as st
from services.database import Database
from services.kendaraan_repo import KendaraanRepo
from services.penyewa_repo import PenyewaRepo
from services.sewa_repo import SewaRepo
from ui.halaman import halaman_kendaraan, halaman_sewa

db = Database()
k_repo, p_repo, s_repo = KendaraanRepo(db), PenyewaRepo(db), SewaRepo(db)

st.title("Rental Kendaraan")
menu = st.sidebar.radio("Menu", ["Kendaraan", "Sewa"])

if menu == "Kendaraan":
    halaman_kendaraan(k_repo)
else:
    halaman_sewa(k_repo, p_repo, s_repo)

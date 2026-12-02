import streamlit as st
from datetime import date
from models.kendaraan import Motor, MobilMewah

def halaman_kendaraan(repo):
    st.header("Data Kendaraan")
    with st.form("form_kendaraan"):
        nama = st.text_input("Nama kendaraan")
        jenis = st.selectbox("Jenis", ["Motor", "Mobil Mewah"])
        tarif = st.number_input("Tarif per hari", min_value=1, value=80000)
        simpan = st.form_submit_button("Simpan")
    if simpan:
        kelas = Motor if jenis == "Motor" else MobilMewah
        repo.tambah(kelas(nama, tarif))
        st.success("Kendaraan tersimpan")
    st.table([
        {"ID": i, "Nama": k.nama, "Jenis": k.jenis, "Tarif": k.tarif}
        for i, k in repo.semua()
    ])

def halaman_sewa(k_repo, p_repo, s_repo):
    st.header("Catat Sewa")
    pilih_k = st.selectbox("Kendaraan", k_repo.semua(),
                        format_func=lambda x: x[1].nama)
    pilih_p = st.selectbox("Penyewa", p_repo.semua(),
                        format_func=lambda x: x[1])
    tgl = st.date_input("Tanggal sewa", date.today())
    hari = st.number_input("Lama sewa (hari)", min_value=1, value=1)
    if st.button("Simpan sewa"):
        id_k, kendaraan = pilih_k
        total = kendaraan.hitung_biaya(hari)
        s_repo.simpan(id_k, pilih_p[0], tgl, hari, total)
        st.success(f"Sewa tersimpan. Total: Rp{total:,}")
    st.subheader("Riwayat Sewa")
    st.table([
        {"Penyewa": p, "Kendaraan": k, "Tanggal": str(t),
        "Hari": h, "Total": int(b)}
        for p, k, t, h, b in s_repo.riwayat()
    ])

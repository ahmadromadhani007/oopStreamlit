import streamlit as st
from datetime import date
from models.kendaraan import Motor, MobilMewah
from services.database import DatabaseTerkaitError


# --- HELPER POP-UP NOTIFIKASI ---
def kirim_notif(pesan, ikon="✅"):
    st.session_state["notif"] = (pesan, ikon)


def tampilkan_notif():
    if "notif" in st.session_state:
        pesan, ikon = st.session_state.pop("notif")
        st.toast(pesan, icon=ikon)
        st.success(f"{ikon} {pesan}")


# --- HALAMAN KENDARAAN ---
def halaman_kendaraan(repo):
    st.header("Data Kendaraan")
    tampilkan_notif()

    # 1. Create
    with st.form("form_kendaraan"):
        nama = st.text_input("Nama kendaraan")
        jenis = st.selectbox("Jenis", ["Motor", "Mobil Mewah"])
        tarif = st.number_input("Tarif per hari", min_value=0, value=80000)
        simpan = st.form_submit_button("Simpan")

    if simpan:
        kelas = Motor if jenis == "Motor" else MobilMewah
        try:
            repo.tambah(kelas(nama, tarif))
            kirim_notif(f"Kendaraan '{nama}' berhasil disimpan!", "✅")
            st.rerun()
        except ValueError as e:
            st.error(str(e))

    # 2. Update & Delete
    data = repo.semua()
    if data:
        st.subheader("Kelola Armada")
        pilih = st.selectbox(
            "Pilih kendaraan",
            data,
            format_func=lambda x: f"#{x[0]} - {x[1].nama} ({x[1].jenis})",
        )

        with st.form("form_edit_kendaraan"):
            nama_baru = st.text_input("Nama kendaraan baru", value=pilih[1].nama)
            jenis_baru = st.selectbox(
                "Jenis baru",
                ["Motor", "Mobil Mewah"],
                index=0 if pilih[1].jenis == "Motor" else 1,
            )
            tarif_baru = st.number_input("Tarif baru", min_value=1, value=int(pilih[1].tarif))

            col1, col2 = st.columns(2)
            with col1:
                btn_ubah = st.form_submit_button("Simpan Perubahan")
            with col2:
                btn_hapus = st.form_submit_button("Hapus Kendaraan")

        if btn_ubah:
            if not nama_baru.strip():
                st.error("Nama kendaraan tidak boleh kosong.")
            else:
                repo.ubah(pilih[0], nama_baru, jenis_baru, tarif_baru)
                kirim_notif(f"Data '{nama_baru}' berhasil diperbarui!", "✏️")
                st.rerun()

        if btn_hapus:
            try:
                repo.hapus(pilih[0])
                kirim_notif(f"Kendaraan '{pilih[1].nama}' berhasil dihapus!", "🗑️")
                st.rerun()
            except DatabaseTerkaitError:
                st.error("Tidak bisa dihapus: kendaraan masih dipakai di data sewa.")

    # 3. Read
    st.subheader("Daftar Kendaraan")
    st.table([
        {"ID": i, "Nama": k.nama, "Jenis": k.jenis, "Tarif": f"Rp {k.tarif:,.0f}"}
        for i, k in data
    ])


# --- HALAMAN PENYEWA ---
def halaman_penyewa(repo):
    st.header("Data Penyewa")
    tampilkan_notif()

    # 1. Create
    with st.form("form_penyewa"):
        nama = st.text_input("Nama Penyewa")
        no_hp = st.text_input("Nomor HP")
        simpan = st.form_submit_button("Simpan Penyewa")

    if simpan:
        if not nama.strip():
            st.error("Nama penyewa wajib diisi.")
        else:
            repo.tambah(nama, no_hp)
            kirim_notif(f"Penyewa '{nama}' berhasil disimpan!", "✅")
            st.rerun()

    # 2. Update & Delete
    data = repo.semua()
    if data:
        st.subheader("Kelola Penyewa")
        pilih = st.selectbox(
            "Pilih Penyewa",
            data,
            format_func=lambda x: f"#{x[0]} - {x[1]} ({x[2] or '-'})",
        )

        with st.form("form_edit_penyewa"):
            nama_baru = st.text_input("Nama baru", value=pilih[1])
            hp_baru = st.text_input("No HP baru", value=pilih[2] or "")

            col1, col2 = st.columns(2)
            with col1:
                btn_ubah = st.form_submit_button("Simpan Perubahan")
            with col2:
                btn_hapus = st.form_submit_button("Hapus Penyewa")

        if btn_ubah:
            if not nama_baru.strip():
                st.error("Nama penyewa tidak boleh kosong.")
            else:
                repo.ubah(pilih[0], nama_baru, hp_baru)
                kirim_notif(f"Data penyewa '{nama_baru}' berhasil diperbarui!", "✏️")
                st.rerun()

        if btn_hapus:
            try:
                repo.hapus(pilih[0])
                kirim_notif(f"Penyewa '{pilih[1]}' berhasil dihapus!", "🗑️")
                st.rerun()
            except DatabaseTerkaitError:
                st.error("Tidak bisa dihapus: penyewa masih memiliki riwayat sewa.")

    # 3. Read
    st.subheader("Daftar Penyewa")
    st.table([
        {"ID": p[0], "Nama": p[1], "No HP": p[2] or "-"}
        for p in data
    ])


# --- HALAMAN TRANSAKSI SEWA ---
def halaman_sewa(kendaraan_repo, penyewa_repo, sewa_repo):
    st.header("Transaksi Sewa")
    tampilkan_notif()

    daftar_kendaraan = kendaraan_repo.semua()
    daftar_penyewa = penyewa_repo.semua()

    if not daftar_kendaraan or not daftar_penyewa:
        st.warning("Data kendaraan atau penyewa masih kosong. Tambahkan terlebih dahulu.")
        return

    # 1. Create
    with st.form("form_sewa"):
        pilih_penyewa = st.selectbox(
            "Pilih Penyewa",
            daftar_penyewa,
            format_func=lambda x: f"{x[1]} ({x[2] or '-'})",
        )
        pilih_kendaraan = st.selectbox(
            "Pilih Kendaraan",
            daftar_kendaraan,
            format_func=lambda x: f"{x[1].nama} ({x[1].jenis}) - Rp {x[1].tarif:,.0f}/hari",
        )
        tgl_sewa = st.date_input("Tanggal Sewa", value=date.today())
        lama_hari = st.number_input("Lama Sewa (Hari)", min_value=1, value=1)
        simpan_sewa = st.form_submit_button("Simpan Transaksi")

    if simpan_sewa:
        obj_k = pilih_kendaraan[1]
        total_biaya = (
            obj_k.hitung_biaya(lama_hari)
            if hasattr(obj_k, "hitung_biaya")
            else obj_k.tarif * lama_hari
        )

        try:
            sewa_repo.simpan(
                id_kendaraan=pilih_kendaraan[0],
                id_penyewa=pilih_penyewa[0],
                tgl=tgl_sewa,
                hari=lama_hari,
                total=total_biaya,
            )
            kirim_notif(f"Transaksi tersimpan! Total: Rp {total_biaya:,.0f}", "✅")
            st.rerun()
        except Exception as e:
            st.error(f"Gagal menyimpan transaksi: {e}")

    # 2. Update & Delete
    data_sewa = sewa_repo.riwayat()
    if data_sewa:
        st.subheader("Kelola Riwayat Sewa")
        pilih_sewa = st.selectbox(
            "Pilih Transaksi",
            data_sewa,
            format_func=lambda x: f"ID #{x[0]} | {x[1]} - {x[2]} ({x[3]})",
        )

        obj_k_edit = next((k for _, k in daftar_kendaraan if k.nama == pilih_sewa[2]), None)

        with st.form("form_edit_sewa"):
            tgl_baru = st.date_input("Tanggal Sewa Baru", value=pilih_sewa[3])
            hari_baru = st.number_input("Lama Sewa Baru (Hari)", min_value=1, value=int(pilih_sewa[4]))

            col1, col2 = st.columns(2)
            with col1:
                btn_ubah_sewa = st.form_submit_button("Simpan Perubahan")
            with col2:
                btn_hapus_sewa = st.form_submit_button("Hapus Transaksi")

        if btn_ubah_sewa:
            if obj_k_edit and hasattr(obj_k_edit, "hitung_biaya"):
                total_baru = obj_k_edit.hitung_biaya(hari_baru)
            elif obj_k_edit:
                total_baru = obj_k_edit.tarif * hari_baru
            else:
                tarif_lama = int(pilih_sewa[5]) // int(pilih_sewa[4])
                total_baru = tarif_lama * hari_baru

            sewa_repo.ubah(pilih_sewa[0], tgl_baru, hari_baru, total_baru)
            kirim_notif(f"Transaksi #{pilih_sewa[0]} diperbarui! Total baru: Rp {total_baru:,.0f}", "✏️")
            st.rerun()

        if btn_hapus_sewa:
            sewa_repo.hapus(pilih_sewa[0])
            kirim_notif(f"Transaksi #{pilih_sewa[0]} berhasil dihapus!", "🗑️")
            st.rerun()

        # 3. Read
        st.subheader("Riwayat Sewa")
        st.table([
            {
                "ID": r[0],
                "Penyewa": r[1],
                "Kendaraan": r[2],
                "Tanggal": r[3],
                "Lama (Hari)": r[4],
                "Total Biaya": f"Rp {r[5]:,.0f}",
            }
            for r in data_sewa
        ])
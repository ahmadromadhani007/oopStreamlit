from models.kendaraan import Motor, MobilMewah


class KendaraanRepo:
    def __init__(self, db):
        self.db = db

    def semua(self):
        baris = self.db.ambil(
            "SELECT id_kendaraan, nama, jenis, tarif_per_hari "
            "FROM kendaraan ORDER BY id_kendaraan"
        )
        hasil = []
        for id_k, nama, jenis, tarif in baris:
            kelas = MobilMewah if jenis == "Mobil Mewah" else Motor
            hasil.append((id_k, kelas(nama, int(tarif))))
        return hasil

    def tambah(self, k):
        self.db.jalankan(
            "INSERT INTO kendaraan (nama, jenis, tarif_per_hari) "
            "VALUES (%s, %s, %s)",
            (k.nama, k.jenis, k.tarif),
        )

    def ubah(self, id_kendaraan, nama_baru, jenis_baru, tarif_baru):
        self.db.jalankan(
            "UPDATE kendaraan SET nama = %s, jenis = %s, tarif_per_hari = %s "
            "WHERE id_kendaraan = %s",
            (nama_baru, jenis_baru, tarif_baru, id_kendaraan),
        )

    def hapus(self, id_kendaraan):
        self.db.jalankan(
            "DELETE FROM kendaraan WHERE id_kendaraan = %s",
            (id_kendaraan,),
        )
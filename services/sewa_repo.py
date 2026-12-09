class SewaRepo:
    def __init__(self, db):
        self.db = db

    def simpan(self, id_kendaraan, id_penyewa, tgl, hari, total):
        self.db.jalankan(
            "INSERT INTO sewa (id_kendaraan, id_penyewa, tgl_sewa, "
            "lama_hari, total_biaya) VALUES (%s, %s, %s, %s, %s)",
            (id_kendaraan, id_penyewa, tgl, hari, total),
        )

    def riwayat(self):
        return self.db.ambil(
            "SELECT s.id_sewa, p.nama, k.nama, s.tgl_sewa, s.lama_hari, s.total_biaya "
            "FROM sewa s "
            "JOIN penyewa p ON p.id_penyewa = s.id_penyewa "
            "JOIN kendaraan k ON k.id_kendaraan = s.id_kendaraan "
            "ORDER BY s.id_sewa"
        )

    def ubah(self, id_sewa, tgl_baru, hari_baru, total_baru):
        self.db.jalankan(
            "UPDATE sewa SET tgl_sewa = %s, lama_hari = %s, total_biaya = %s "
            "WHERE id_sewa = %s",
            (tgl_baru, hari_baru, total_baru, id_sewa),
        )

    def hapus(self, id_sewa):
        self.db.jalankan(
            "DELETE FROM sewa WHERE id_sewa = %s",
            (id_sewa,),
        )
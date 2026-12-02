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
            "SELECT p.nama, k.nama, s.tgl_sewa, s.lama_hari, s.total_biaya "
            "FROM sewa s "
            "JOIN penyewa p ON p.id_penyewa = s.id_penyewa "
            "JOIN kendaraan k ON k.id_kendaraan = s.id_kendaraan "
            "ORDER BY s.id_sewa"
        )

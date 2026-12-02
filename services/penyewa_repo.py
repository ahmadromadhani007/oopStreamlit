class PenyewaRepo:
    def __init__(self, db):
        self.db = db

    def semua(self):
        return self.db.ambil(
            "SELECT id_penyewa, nama FROM penyewa ORDER BY nama"
        )

    def tambah(self, nama, no_hp):
        self.db.jalankan(
            "INSERT INTO penyewa (nama, no_hp) VALUES (%s, %s)",
            (nama, no_hp),
        )

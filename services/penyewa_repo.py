class PenyewaRepo:
    def __init__(self, db):
        self.db = db

    def semua(self):
        return self.db.ambil(
            "SELECT id_penyewa, nama, no_hp FROM penyewa ORDER BY id_penyewa"
        )

    def tambah(self, nama, no_hp):
        self.db.jalankan(
            "INSERT INTO penyewa (nama, no_hp) VALUES (%s, %s)",
            (nama, no_hp),
        )

    def ubah(self, id_penyewa, nama_baru, hp_baru):
        self.db.jalankan(
            "UPDATE penyewa SET nama = %s, no_hp = %s WHERE id_penyewa = %s",
            (nama_baru, hp_baru, id_penyewa),
        )

    def hapus(self, id_penyewa):
        self.db.jalankan(
            "DELETE FROM penyewa WHERE id_penyewa = %s",
            (id_penyewa,),
        )
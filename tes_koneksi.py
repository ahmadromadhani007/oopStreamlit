from services.database import Database

db = Database()
hasil = db.ambil("SELECT COUNT(*) FROM kendaraan")
print("Koneksi berhasil, jumlah kendaraan:", hasil[0][0])
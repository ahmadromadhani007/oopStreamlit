from models.kendaraan import Motor, MobilMewah
from services.database import Database, DataTerkaitError
from services.kendaraan_repo import KendaraanRepo

repo = KendaraanRepo(Database())
hasil = []

def uji(kode, nama, fungsi):
    try:
        ok = fungsi()
    except Exception as e:
        ok = False
    hasil.append(ok)
    print(kode, "LULUS" if ok else "GAGAL", "-", nama)

def ada(nama):
    return any(k.nama == nama for _, k in repo.semua())

def id_dari(nama):
    return [i for i, k in repo.semua() if k.nama == nama][0]

def t1():
    repo.tambah(Motor("Uji Motor", 70000))
    return ada("Uji Motor")

def t2():
    try:
        Motor("Uji", 0)
    except ValueError:
        return True
    return False

def t3():
    try:
        Motor("   ", 50000)
    except ValueError:
        return True
    return False

def t4():
    repo.ubah_tarif(id_dari("Uji Motor"), 75000)
    tarif = dict((k.nama, k.tarif) for _, k in repo.semua())
    return tarif["Uji Motor"] == 75000

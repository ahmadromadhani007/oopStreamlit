from abc import ABC, abstractmethod

class Kendaraan(ABC):
    def __init__(self, nama, tarif):
        self.__nama = nama
        self.__tarif = tarif

    @property
    def nama(self):
        return self.__nama

    @property
    def tarif(self):
        return self.__tarif

    @abstractmethod
    def hitung_biaya(self, hari):
        pass

class Motor(Kendaraan):
    jenis = "Motor"

    def hitung_biaya(self, hari):
        return self.tarif * hari

class MobilMewah(Kendaraan):
    jenis = "Mobil Mewah"

    def hitung_biaya(self, hari):
        return self.tarif * hari + 100000

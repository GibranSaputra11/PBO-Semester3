# File: perpustakaan.py

class Buku:
    def __init__(self, judul, pengarang):
        self.__judul = judul
        self.__pengarang = pengarang

    def tampilInfo(self):
        print(f"Judul     : {self.__judul}")
        print(f"Pengarang : {self.__pengarang}")


class Anggota:
    def __init__(self, nama, id_anggota):
        self.__nama = nama
        self.__id_anggota = id_anggota

    def pinjamBuku(self, buku: Buku):
        print(f"{self.__nama} meminjam buku berikut:")
        buku.tampilInfo()


# === Uji coba ===
b1 = Buku("Pemrograman Berorientasi Objek", "Asroni")
a1 = Anggota("Andi", 1001)
a1.pinjamBuku(b1)
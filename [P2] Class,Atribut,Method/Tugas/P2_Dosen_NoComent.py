class Dosen:
    def __init__(self, nama, nidn):
        self.__nama = nama
        self.__nidn = nidn

    def tampilProfil(self):
        print(f"Nama Dosen : {self.__nama}")
        print(f"NIDN Dosen : {self.__nidn}")

nama = input("Masukkan Nama Dosen : ")
nidn = int(input("Masukkan NIDN Dosen : "))

print(end="\n")
print("======== Data Dosen ========")

dosen1 = Dosen("Dr. Budi", 123456)
dosen1.tampilProfil()

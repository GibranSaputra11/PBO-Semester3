class Dosen:
    def __init__(self, nama, nidn):
        self.__nama = nama # private attribute     
        self.__nidn = nidn # private attribute

    def tampilProfil(self):
        print(f"Nama Dosen : {self.__nama}") # akses private attribute di dalam class
        print(f"NIDN Dosen : {self.__nidn}") # akses private attribute di dalam class

nama = input("Masukkan Nama Dosen : ") # input nama dosen
nidn = int(input("Masukkan NIDN Dosen : ")) # input nidn dosen

print(end= " \n") # nambah jarak baris kayak endline
print("======== Data Dosen ========")

dosen1 = Dosen("Dr. Budi", 123456) # membuat obajek untuk class Dosen dengan nama dosen1
dosen1.tampilProfil() # memanggil methot tampilProfil dari objek dosen1
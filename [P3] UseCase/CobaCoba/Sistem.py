# === Kelas Petugas ===
class Petugas:
    def __init__(self, nama, tugas):
        self.nama = nama
        self.tugas = tugas

    def tampil_info(self):
        print(f"Petugas: {self.nama} | Tugas: {self.tugas}")


# === Kelas Tanaman (superclass) ===
class Tanaman:
    def __init__(self, nama, usia, kelembapan, petugas):
        self.nama = nama
        self.usia = usia
        self.kelembapan = kelembapan
        self.petugas = petugas

    def siram(self):
        print(f"{self.nama} disiram oleh {self.petugas.nama}")

    def pupuk(self):
        print(f"{self.nama} diberi pupuk oleh {self.petugas.nama}")

    def tampil_info(self):
        print(f"Tanaman: {self.nama}")
        print(f"  Usia: {self.usia} hari")
        print(f"  Kelembapan tanah: {self.kelembapan}%")
        print(f"  Petugas: {self.petugas.nama} ({self.petugas.tugas})")
        print("-" * 35)


# === Subclass Padi ===
class Padi(Tanaman):
    def siram(self):
        print(f"Padi {self.nama} disiram menggunakan sistem irigasi oleh {self.petugas.nama}")

    def pupuk(self):
        print(f"Padi {self.nama} diberi pupuk urea oleh {self.petugas.nama}")


# === Subclass Jagung ===
class Jagung(Tanaman):
    def siram(self):
        print(f"Jagung {self.nama} disiram manual oleh {self.petugas.nama}")

    def pupuk(self):
        print(f"Jagung {self.nama} diberi pupuk kompos oleh {self.petugas.nama}")


# === Kelas Kebun ===
class Kebun:
    def __init__(self):
        self.daftar_tanaman = []

    def tambah_tanaman(self, tanaman):
        self.daftar_tanaman.append(tanaman)
        print(f"✅ Tanaman '{tanaman.nama}' berhasil ditambahkan ke kebun!")

    def tampil_semua(self):
        if not self.daftar_tanaman:
            print("Belum ada tanaman di kebun.")
        else:
            print("\n=== Data Tanaman di Kebun ===")
            for tanaman in self.daftar_tanaman:
                tanaman.tampil_info()


# === Program Utama ===
def main():
    kebun = Kebun()

    # Contoh Petugas
    petugas1 = Petugas("Andi", "penyiraman")
    petugas2 = Petugas("Budi", "pemupukan")

    while True:
        print("\n=== SISTEM PEMANTAUAN TANAMAN ===")
        print("1. Tambah Tanaman")
        print("2. Lihat Semua Tanaman")
        print("3. Siram Tanaman")
        print("4. Pupuk Tanaman")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            nama = input("Nama tanaman: ")
            usia = int(input("Usia tanaman (hari): "))
            kelembapan = float(input("Kelembapan tanah (%): "))
            jenis = input("Jenis tanaman (padi/jagung): ").lower()

            # Pilih petugas
            print("Pilih petugas:")
            print("1. Andi (penyiraman)")
            print("2. Budi (pemupukan)")
            pilih_petugas = input("Masukkan nomor petugas: ")
            petugas = petugas1 if pilih_petugas == "1" else petugas2

            # Buat objek tanaman
            if jenis == "padi":
                tanaman = Padi(nama, usia, kelembapan, petugas)
            elif jenis == "jagung":
                tanaman = Jagung(nama, usia, kelembapan, petugas)
            else:
                tanaman = Tanaman(nama, usia, kelembapan, petugas)

            kebun.tambah_tanaman(tanaman)

        elif pilihan == "2":
            kebun.tampil_semua()

        elif pilihan == "3":
            nama_tanaman = input("Masukkan nama tanaman yang ingin disiram: ")
            for t in kebun.daftar_tanaman:
                if t.nama.lower() == nama_tanaman.lower():
                    t.siram()
                    break
            else:
                print("Tanaman tidak ditemukan.")

        elif pilihan == "4":
            nama_tanaman = input("Masukkan nama tanaman yang ingin dipupuk: ")
            for t in kebun.daftar_tanaman:
                if t.nama.lower() == nama_tanaman.lower():
                    t.pupuk()
                    break
            else:
                print("Tanaman tidak ditemukan.")

        elif pilihan == "5":
            print("Terima kasih! Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()

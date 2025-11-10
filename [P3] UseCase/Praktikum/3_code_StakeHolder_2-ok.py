# ============================================================
# SISTEM PEMESANAN RUANGAN (Interaktif via Terminal)
# ============================================================
# Login:
#   Username : asroni
#   Password : 123
# ============================================================

from datetime import datetime

# ============================================================
# Class: Pengguna
# ============================================================
class Pengguna:
    def __init__(self, id_pengguna, nama, username, password, peran):
        self.id_pengguna = id_pengguna
        self.nama = nama
        self.username = username
        self.password = password
        self.peran = peran
        self.logged_in = False

    def login(self, username, password):
        if self.username == username and self.password == password:
            self.logged_in = True
            print(f"\n✅ Selamat datang, {self.nama} ({self.peran})!")
            return True
        else:
            print("❌ Login gagal. Username atau password salah.")
            return False

    def logout(self):
        if self.logged_in:
            self.logged_in = False
            print(f"👋 {self.nama} telah logout.\n")

# ============================================================
# Class: Ruangan
# ============================================================
class Ruangan:
    def __init__(self, id_ruangan, nama_ruangan, kapasitas, status="Tersedia"):
        self.id_ruangan = id_ruangan
        self.nama_ruangan = nama_ruangan
        self.kapasitas = kapasitas
        self.status = status

    def ubah_status(self, status_baru):
        self.status = status_baru
        print(f"🔄 Status ruangan '{self.nama_ruangan}' diubah menjadi '{status_baru}'.")

# ============================================================
# Class: Pemesanan
# ============================================================
class Pemesanan:
    def __init__(self, pengguna, ruangan, tanggal, waktu_mulai, waktu_selesai):
        self.id_pemesanan = datetime.now().strftime("%Y%m%d%H%M%S")
        self.pengguna = pengguna
        self.ruangan = ruangan
        self.tanggal = tanggal
        self.waktu_mulai = waktu_mulai
        self.waktu_selesai = waktu_selesai
        self.status = "Aktif"
        print(f"\n📅 Pemesanan berhasil dibuat untuk ruangan {ruangan.nama_ruangan} pada {tanggal}.")
        ruangan.ubah_status("Dipakai")

    def batalkan(self):
        print(f"❌ Pemesanan {self.id_pemesanan} dibatalkan.")
        self.status = "Dibatalkan"
        self.ruangan.ubah_status("Tersedia")

# ============================================================
# Fungsi bantu: tampilkan daftar ruangan
# ============================================================
def tampilkan_ruangan(daftar_ruangan):
    print("\n📋 Daftar Ruangan Tersedia:")
    for i, r in enumerate(daftar_ruangan, start=1):
        print(f"{i}. {r.nama_ruangan} | Kapasitas: {r.kapasitas} | Status: {r.status}")

# ============================================================
# Fungsi utama
# ============================================================
def main():
    # Inisialisasi pengguna tunggal
    user = Pengguna(1, "Asroni", "asroni", "123", "Administrator")

    # Daftar ruangan awal
    daftar_ruangan = [
        Ruangan(1, "Ruang Kuliah 1", 40),
        Ruangan(2, "Ruang Seminar", 60),
        Ruangan(3, "Lab Komputer", 25)
    ]

    print("=== SISTEM PEMESANAN RUANGAN KAMPUS ===")

    while True:
        print("\nMasukkan kredensial login Anda.")
        username = input("Username: ")
        password = input("Password: ")

        if not user.login(username, password):
            continue

        while user.logged_in:
            print("\n📌 MENU UTAMA")
            print("1. Lihat daftar ruangan")
            print("2. Pesan ruangan")
            print("3. Ubah status ruangan")
            print("4. Logout")

            pilih = input("Pilih menu: ")

            if pilih == "1":
                tampilkan_ruangan(daftar_ruangan)

            elif pilih == "2":
                tampilkan_ruangan(daftar_ruangan)
                idx = int(input("Pilih nomor ruangan untuk dipesan: ")) - 1
                tanggal = input("Tanggal (YYYY-MM-DD): ")
                mulai = input("Waktu mulai (HH:MM): ")
                selesai = input("Waktu selesai (HH:MM): ")
                if daftar_ruangan[idx].status == "Tersedia":
                    Pemesanan(user, daftar_ruangan[idx], tanggal, mulai, selesai)
                else:
                    print("⚠️ Ruangan sedang dipakai, tidak bisa dipesan.")

            elif pilih == "3":
                tampilkan_ruangan(daftar_ruangan)
                idx = int(input("Pilih nomor ruangan untuk ubah status: ")) - 1
                status_baru = input("Masukkan status baru (Tersedia/Dipakai): ")
                daftar_ruangan[idx].ubah_status(status_baru)

            elif pilih == "4":
                user.logout()
                break

            else:
                print("❌ Pilihan tidak valid, coba lagi.")

# ============================================================
# Jalankan program
# ============================================================
if __name__ == "__main__":
    main()
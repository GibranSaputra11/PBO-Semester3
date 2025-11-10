from datetime import datetime
import uuid # Digunakan untuk ID unik yang lebih baik

# ============================================================
# Class: Pengguna (Super Class) - Disesuaikan untuk Kasir/Staf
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
        self.logged_in = False
        print(f"👋 {self.nama} telah logout.\n")

# ============================================================
# Class: Kasir (Turunan Pengguna)
# ============================================================
class Kasir(Pengguna):
    def mengkonfirmasi_pemesanan(self, pesanan):
        if pesanan.status == "Menunggu Konfirmasi":
            pesanan.status = "Diproses"
            print(f"✅ Pesanan {pesanan.id_pesanan} ({pesanan.nama_pemesan}) telah **dikonfirmasi** dan **Diproses**.")
        else:
            print(f"❌ Pesanan {pesanan.id_pesanan} sudah berstatus **{pesanan.status}**.")

    def melakukan_pembayaran(self, pesanan):
        if pesanan.status == "Diproses":
            pesanan.status = "Selesai/Dibayar"
            print(f"💰 Pembayaran sebesar Rp {pesanan.total_harga} telah **diterima**.")
        elif pesanan.status == "Menunggu Konfirmasi":
             print(f"❌ Pesanan {pesanan.id_pesanan} belum dikonfirmasi. Status: **{pesanan.status}**.")
        else:
             print(f"❌ Pesanan {pesanan.id_pesanan} sudah selesai dibayar. Status: **{pesanan.status}**.")


    def mengelola_menu(self, daftar_menu):
        print("\n📋 Kelola Menu:")
        for i, m in enumerate(daftar_menu, start=1):
            print(f"{i}. {m.nama_menu} | Status: {m.status}")
        while True:
            try:
                idx_input = input("Pilih menu yang ingin diubah statusnya: ")
                idx = int(idx_input) - 1
                if 0 <= idx < len(daftar_menu):
                    break
                else:
                    print("❌ Nomor menu tidak valid. Silakan coba lagi.")
            except ValueError:
                print("❌ Input tidak valid. Masukkan nomor menu.")

        status_baru = input("Masukkan status baru (Tersedia/Habis): ").capitalize()
        daftar_menu[idx].ubah_status(status_baru)

    def melihat_laporan_penjualan(self, data_pesanan):
        print("\n📊 Laporan Penjualan:")
        if not data_pesanan:
            print("Belum ada pesanan.")
        else:
            for p in data_pesanan:
                detail_pesanan = ", ".join([f"{item['menu'].nama_menu} x{item['jumlah']}" for item in p.items])
                print(f"ID: {p.id_pesanan[:8]}... | Pemesan: {p.nama_pemesan} | Total: Rp{p.total_harga} | Status: **{p.status}** | Detail: {detail_pesanan}")

# ============================================================
# Class: MenuItem
# ============================================================
class MenuItem:
    def __init__(self, id_menu, nama_menu, harga, status="Tersedia"):
        self.id_menu = id_menu
        self.nama_menu = nama_menu
        self.harga = harga
        self.status = status

    def ubah_status(self, status_baru):
        valid_status = ["Tersedia", "Habis"]
        if status_baru in valid_status:
            self.status = status_baru
            print(f"✅ Status menu '{self.nama_menu}' diubah menjadi '{status_baru}'.")
        else:
            print(f"❌ Status '{status_baru}' tidak valid. Status harus 'Tersedia' atau 'Habis'.")

# ============================================================
# Class: Pesanan
# ============================================================
class Pesanan:
    # Disesuaikan untuk menyimpan multiple items
    def __init__(self, nama_pemesan):
        # Menggunakan UUID untuk ID pesanan yang lebih unik dan pendek
        self.id_pesanan = str(uuid.uuid4())
        self.nama_pemesan = nama_pemesan
        # Items adalah list of dict: [{'menu': MenuItem_obj, 'jumlah': int, 'subtotal': int}]
        self.items = []
        self.total_harga = 0
        self.status = "Menunggu Konfirmasi"

    def tambah_item(self, menu_item, jumlah):
        subtotal = menu_item.harga * jumlah
        self.items.append({'menu': menu_item, 'jumlah': jumlah, 'subtotal': subtotal})
        self.total_harga += subtotal

    def cetak_struk(self):
        # Fungsi untuk menampilkan struk
        print("\n" + "="*40)
        print("          STRUK PEMESANAN")
        print("    WARUNG MIE BAKSO GILAR GILAR")
        print("="*40)
        print(f"ID Pesanan: {self.id_pesanan[:8]}")
        print(f"Tanggal:    {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        print(f"Pemesan:    {self.nama_pemesan}")
        print("-"*40)
        print("Menu                         Jml   Harga     Subtotal")
        for item in self.items:
            nama = item['menu'].nama_menu[:25].ljust(25)
            jumlah = str(item['jumlah']).ljust(4)
            harga = str(item['menu'].harga).ljust(7)
            subtotal = str(item['subtotal'])
            print(f"{nama} {jumlah} Rp{harga} Rp{subtotal}")
        print("-"*40)
        print(f"TOTAL HARGA:              Rp {self.total_harga}")
        print("="*40 + "\n")

# ============================================================
# Fungsi: Logika Pemesanan Pelanggan (Tidak perlu login)
# ============================================================
def melakukan_pemesanan_pelanggan(daftar_menu):
    print("\n--- MULAI PEMESANAN ---")
    nama_pemesan = input("Masukkan **Nama Anda** (untuk pemesanan): ")
    if not nama_pemesan.strip():
        print("❌ Nama pemesan tidak boleh kosong.")
        return None

    pesanan_baru = Pesanan(nama_pemesan)
    pesan_lagi = 'y'

    while pesan_lagi.lower() == 'y':
        print("\n📋 Daftar Menu:")
        menu_tersedia = [m for m in daftar_menu if m.status == "Tersedia"]
        if not menu_tersedia:
            print("Semua menu saat ini habis.")
            break

        # Tampilkan menu yang tersedia saja
        menu_map = {} # Untuk mapping nomor input ke object menu
        for i, m in enumerate(menu_tersedia, start=1):
            menu_map[str(i)] = m
            print(f"{i}. {m.nama_menu} | Harga: Rp {m.harga}")
        print("T. Selesai Pemesanan")
        print("--------------------")

        pilihan_menu = input("Pilih nomor menu (atau 'T' untuk selesai): ").upper()

        if pilihan_menu == 'T':
            break

        if pilihan_menu in menu_map:
            menu_terpilih = menu_map[pilihan_menu]
            while True:
                try:
                    jumlah_input = input(f"Jumlah pesanan untuk '{menu_terpilih.nama_menu}': ")
                    jumlah = int(jumlah_input)
                    if jumlah > 0:
                        pesanan_baru.tambah_item(menu_terpilih, jumlah)
                        print(f"✅ Ditambahkan: {jumlah}x {menu_terpilih.nama_menu}")
                        break
                    else:
                        print("❌ Jumlah pesanan harus lebih dari 0.")
                except ValueError:
                    print("❌ Input tidak valid. Masukkan jumlah dalam angka.")

        else:
            print("❌ Pilihan tidak valid.")

        if pesanan_baru.items: # Hanya tanyakan jika sudah ada item
            pesan_lagi = input("Ingin menambah menu lain? (y/n): ")

    if pesanan_baru.items:
        print(f"\n🧾 **Ringkasan Pesanan** untuk {pesanan_baru.nama_pemesan}: Total Rp **{pesanan_baru.total_harga}**")
        pesanan_baru.cetak_struk()
        return pesanan_baru
    else:
        print("❌ Pemesanan dibatalkan atau tidak ada item yang dipilih.")
        return None


# ============================================================
# Fungsi utama
# ============================================================
def main():
    # Hanya butuh satu user, Kasir
    kasir = Kasir(1, "Asep", "asep", "123", "Kasir")

    daftar_menu = [
        MenuItem(1, "Mie Ayam Original", 12000),
        MenuItem(2, "Mie Ayam Bakso", 15000),
        MenuItem(3, "Es Teh Manis", 5000),
        MenuItem(4, "Bakso Urat", 18000),
    ]

    riwayat_pesanan = []
    user_aktif = None

    while True:
        print("\n" + "="*40)
        print("WARUNG MIE BAKSO GILAR GILAR")
        print("="*40)

        # Jika ada user yang login (hanya Kasir yang perlu)
        if user_aktif and user_aktif.logged_in:
            if user_aktif.peran == "Kasir":
                print("\n**MENU KASIR**")
                print("1. Konfirmasi Pesanan\n2. Pembayaran\n3. Kelola Menu\n4. Lihat Laporan\n5. Logout")
                pilih = input("Pilih: ")

                if pilih == "1":
                    if riwayat_pesanan:
                        # Kasir memilih pesanan mana yang akan dikonfirmasi
                        print("\nPesanan yang menunggu konfirmasi:")
                        waiting_orders = [p for p in riwayat_pesanan if p.status == "Menunggu Konfirmasi"]
                        if waiting_orders:
                            for i, p in enumerate(waiting_orders, 1):
                                detail = ", ".join([f"{item['menu'].nama_menu} x{item['jumlah']}" for item in p.items])
                                print(f"{i}. ID: {p.id_pesanan[:8]} | Pemesan: {p.nama_pemesan} | Total: Rp{p.total_harga} | Detail: {detail}")

                            try:
                                idx_konfirmasi = int(input("Pilih nomor pesanan untuk dikonfirmasi: ")) - 1
                                if 0 <= idx_konfirmasi < len(waiting_orders):
                                    user_aktif.mengkonfirmasi_pemesanan(waiting_orders[idx_konfirmasi])
                                else:
                                    print("❌ Nomor tidak valid.")
                            except ValueError:
                                print("❌ Input harus berupa angka.")
                        else:
                            print("Belum ada pesanan untuk dikonfirmasi.")
                    else:
                        print("Belum ada pesanan.")

                elif pilih == "2":
                    if riwayat_pesanan:
                        # Kasir memilih pesanan mana yang akan dibayar
                        print("\nPesanan yang siap dibayar (Status Diproses):")
                        ready_orders = [p for p in riwayat_pesanan if p.status == "Diproses"]
                        if ready_orders:
                            for i, p in enumerate(ready_orders, 1):
                                detail = ", ".join([f"{item['menu'].nama_menu} x{item['jumlah']}" for item in p.items])
                                print(f"{i}. ID: {p.id_pesanan[:8]} | Pemesan: {p.nama_pemesan} | Total: Rp{p.total_harga}")

                            try:
                                idx_bayar = int(input("Pilih nomor pesanan untuk dibayar: ")) - 1
                                if 0 <= idx_bayar < len(ready_orders):
                                    user_aktif.melakukan_pembayaran(ready_orders[idx_bayar])
                                else:
                                    print("❌ Nomor tidak valid.")
                            except ValueError:
                                print("❌ Input harus berupa angka.")
                        else:
                            print("Tidak ada pesanan yang siap dibayar.")
                    else:
                        print("Belum ada pesanan.")

                elif pilih == "3": user_aktif.mengelola_menu(daftar_menu)
                elif pilih == "4": user_aktif.melihat_laporan_penjualan(riwayat_pesanan)
                elif pilih == "5": user_aktif.logout(); user_aktif = None
                else: print("❌ Pilihan tidak valid.")

        # Menu Awal (Non-login)
        else:
            print("\n**MENU UTAMA**")
            print("1. Pesan Makanan (Pelanggan)\n2. Login Staf/Kasir")
            pilih_awal = input("Pilih: ")

            if pilih_awal == "1":
                pesanan = melakukan_pemesanan_pelanggan(daftar_menu)
                if pesanan:
                    riwayat_pesanan.append(pesanan)

            elif pilih_awal == "2":
                print("\n=== LOGIN STAF/KASIR ===")
                username = input("Username: ")
                password = input("Password: ")
                if username == kasir.username and password == kasir.password:
                    user_aktif = kasir
                    user_aktif.login(username, password)
                else:
                    print("❌ Login gagal. Username atau password salah.")

            else:
                print("❌ Pilihan tidak valid.")


if __name__ == "__main__":
    main()
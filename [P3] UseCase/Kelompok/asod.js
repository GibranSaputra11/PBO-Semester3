// ============================================================
// Sistem Kasir - Node.js Version
// ============================================================
import readlineSync from "readline-sync";
import { v4 as uuidv4 } from "uuid";

// ============================================================
// Class: Pengguna (Super Class)
// ============================================================
class Pengguna {
  constructor(id, nama, username, password, peran) {
    this.id_pengguna = id;
    this.nama = nama;
    this.username = username;
    this.password = password;
    this.peran = peran;
    this.logged_in = false;
  }

  login(username, password) {
    if (this.username === username && this.password === password) {
      this.logged_in = true;
      console.log(`\n✅ Selamat datang, ${this.nama} (${this.peran})!`);
      return true;
    } else {
      console.log("❌ Login gagal. Username atau password salah.");
      return false;
    }
  }

  logout() {
    this.logged_in = false;
    console.log(`👋 ${this.nama} telah logout.\n`);
  }
}

// ============================================================
// Class: Kasir (Turunan Pengguna)
// ============================================================
class Kasir extends Pengguna {
  mengkonfirmasiPemesanan(pesanan) {
    if (pesanan.status === "Menunggu Konfirmasi") {
      pesanan.status = "Diproses";
      console.log(
        `✅ Pesanan ${pesanan.id_pesanan} (${pesanan.nama_pemesan}) telah dikonfirmasi dan Diproses.`
      );
    } else {
      console.log(
        `❌ Pesanan ${pesanan.id_pesanan} sudah berstatus ${pesanan.status}.`
      );
    }
  }

  melakukanPembayaran(pesanan) {
    if (pesanan.status === "Diproses") {
      pesanan.status = "Selesai/Dibayar";
      console.log(`💰 Pembayaran sebesar Rp${pesanan.total_harga} telah diterima.`);
    } else if (pesanan.status === "Menunggu Konfirmasi") {
      console.log(`❌ Pesanan ${pesanan.id_pesanan} belum dikonfirmasi.`);
    } else {
      console.log(`❌ Pesanan ${pesanan.id_pesanan} sudah selesai dibayar.`);
    }
  }

  mengelolaMenu(daftarMenu) {
    console.log("\n📋 Kelola Menu:");
    daftarMenu.forEach((m, i) => {
      console.log(`${i + 1}. ${m.nama_menu} | Status: ${m.status}`);
    });
    const idx = readlineSync.questionInt(
      "Pilih menu yang ingin diubah statusnya: "
    );
    if (idx < 1 || idx > daftarMenu.length) {
      console.log("❌ Nomor menu tidak valid.");
      return;
    }

    const statusBaru = readlineSync
      .question("Masukkan status baru (Tersedia/Habis): ")
      .trim();
    daftarMenu[idx - 1].ubahStatus(statusBaru);
  }

  melihatLaporanPenjualan(dataPesanan) {
    console.log("\n📊 Laporan Penjualan:");
    if (dataPesanan.length === 0) {
      console.log("Belum ada pesanan.");
      return;
    }

    dataPesanan.forEach((p) => {
      const detail = p.items
        .map((i) => `${i.menu.nama_menu} x${i.jumlah}`)
        .join(", ");
      console.log(
        `ID: ${p.id_pesanan.slice(0, 8)} | Pemesan: ${p.nama_pemesan} | Total: Rp${p.total_harga} | Status: ${p.status} | Detail: ${detail}`
      );
    });
  }
}

// ============================================================
// Class: MenuItem
// ============================================================
class MenuItem {
  constructor(id, nama, harga, status = "Tersedia") {
    this.id_menu = id;
    this.nama_menu = nama;
    this.harga = harga;
    this.status = status;
  }

  ubahStatus(statusBaru) {
    const valid = ["Tersedia", "Habis"];
    if (valid.includes(statusBaru)) {
      this.status = statusBaru;
      console.log(`✅ Status menu '${this.nama_menu}' diubah menjadi '${statusBaru}'.`);
    } else {
      console.log("❌ Status tidak valid.");
    }
  }
}

// ============================================================
// Class: Pesanan
// ============================================================
class Pesanan {
  constructor(nama_pemesan) {
    this.id_pesanan = uuidv4();
    this.nama_pemesan = nama_pemesan;
    this.items = [];
    this.total_harga = 0;
    this.status = "Menunggu Konfirmasi";
  }

  tambahItem(menu_item, jumlah) {
    const subtotal = menu_item.harga * jumlah;
    this.items.push({ menu: menu_item, jumlah, subtotal });
    this.total_harga += subtotal;
  }

  cetakStruk() {
    console.log("\n========================================");
    console.log("          STRUK PEMESANAN");
    console.log("     WARUNG MIE BAKSO GILAR GILAR");
    console.log("========================================");
    console.log(`ID Pesanan: ${this.id_pesanan.slice(0, 8)}`);
    console.log(`Tanggal:    ${new Date().toLocaleString()}`);
    console.log(`Pemesan:    ${this.nama_pemesan}`);
    console.log("----------------------------------------");
    console.log("Menu                         Jml   Harga   Subtotal");
    this.items.forEach((item) => {
      console.log(
        `${item.menu.nama_menu.padEnd(25)} ${String(item.jumlah).padEnd(4)} Rp${item.menu.harga.toString().padEnd(7)} Rp${item.subtotal}`
      );
    });
    console.log("----------------------------------------");
    console.log(`TOTAL HARGA: Rp${this.total_harga}`);
    console.log("========================================\n");
  }
}

// ============================================================
// Fungsi: Pemesanan Pelanggan
// ============================================================
function melakukanPemesananPelanggan(daftarMenu) {
  console.log("\n--- MULAI PEMESANAN ---");
  const nama = readlineSync.question("Masukkan Nama Anda: ").trim();
  if (!nama) {
    console.log("❌ Nama pemesan tidak boleh kosong.");
    return null;
  }

  const pesanan = new Pesanan(nama);

  while (true) {
    const menuTersedia = daftarMenu.filter((m) => m.status === "Tersedia");
    if (menuTersedia.length === 0) {
      console.log("Semua menu habis.");
      break;
    }

    console.log("\n📋 Daftar Menu:");
    menuTersedia.forEach((m, i) =>
      console.log(`${i + 1}. ${m.nama_menu} | Harga: Rp${m.harga}`)
    );
    console.log("T. Selesai Pemesanan");

    const pilihan = readlineSync.question("Pilih nomor menu: ").toUpperCase();
    if (pilihan === "T") break;

    const idx = parseInt(pilihan) - 1;
    if (isNaN(idx) || idx < 0 || idx >= menuTersedia.length) {
      console.log("❌ Pilihan tidak valid.");
      continue;
    }

    const jumlah = readlineSync.questionInt(
      `Jumlah pesanan untuk '${menuTersedia[idx].nama_menu}': `
    );
    if (jumlah > 0) {
      pesanan.tambahItem(menuTersedia[idx], jumlah);
      console.log(`✅ Ditambahkan: ${jumlah}x ${menuTersedia[idx].nama_menu}`);
    } else {
      console.log("❌ Jumlah harus > 0.");
    }

    const lagi = readlineSync.question("Tambah menu lain? (y/n): ");
    if (lagi.toLowerCase() !== "y") break;
  }

  if (pesanan.items.length > 0) {
    console.log(
      `\n🧾 Ringkasan Pesanan: Total Rp${pesanan.total_harga}`
    );
    pesanan.cetakStruk();
    return pesanan;
  } else {
    console.log("❌ Pemesanan dibatalkan.");
    return null;
  }
}

// ============================================================
// Fungsi utama
// ============================================================
function main() {
  const kasir = new Kasir(1, "Asep", "asep", "123", "Kasir");

  const daftarMenu = [
    new MenuItem(1, "Mie Ayam Original", 12000),
    new MenuItem(2, "Mie Ayam Bakso", 15000),
    new MenuItem(3, "Es Teh Manis", 5000),
    new MenuItem(4, "Bakso Urat", 18000),
  ];

  const riwayatPesanan = [];
  let userAktif = null;

  while (true) {
    console.log("\n========================================");
    console.log(" WARUNG MIE BAKSO GILAR GILAR ");
    console.log("========================================");

    if (userAktif && userAktif.logged_in) {
      console.log("\n**MENU KASIR**");
      console.log("1. Konfirmasi Pesanan");
      console.log("2. Pembayaran");
      console.log("3. Kelola Menu");
      console.log("4. Lihat Laporan");
      console.log("5. Logout");

      const pilih = readlineSync.question("Pilih: ");
      switch (pilih) {
        case "1":
          const waiting = riwayatPesanan.filter(
            (p) => p.status === "Menunggu Konfirmasi"
          );
          if (waiting.length === 0) {
            console.log("Tidak ada pesanan menunggu konfirmasi.");
            break;
          }
          waiting.forEach((p, i) =>
            console.log(`${i + 1}. ${p.nama_pemesan} - Rp${p.total_harga}`)
          );
          const idxKonfirmasi = readlineSync.questionInt("Pilih nomor pesanan: ") - 1;
          if (waiting[idxKonfirmasi]) {
            userAktif.mengkonfirmasiPemesanan(waiting[idxKonfirmasi]);
          }
          break;

        case "2":
          const ready = riwayatPesanan.filter((p) => p.status === "Diproses");
          if (ready.length === 0) {
            console.log("Tidak ada pesanan siap dibayar.");
            break;
          }
          ready.forEach((p, i) =>
            console.log(`${i + 1}. ${p.nama_pemesan} - Rp${p.total_harga}`)
          );
          const idxBayar = readlineSync.questionInt("Pilih nomor pesanan: ") - 1;
          if (ready[idxBayar]) {
            userAktif.melakukanPembayaran(ready[idxBayar]);
          }
          break;

        case "3":
          userAktif.mengelolaMenu(daftarMenu);
          break;

        case "4":
          userAktif.melihatLaporanPenjualan(riwayatPesanan);
          break;

        case "5":
          userAktif.logout();
          userAktif = null;
          break;

        default:
          console.log("❌ Pilihan tidak valid.");
      }
    } else {
      console.log("\n**MENU UTAMA**");
      console.log("1. Pesan Makanan (Pelanggan)");
      console.log("2. Login Staf/Kasir");
      const pilihAwal = readlineSync.question("Pilih: ");

      if (pilihAwal === "1") {
        const pesanan = melakukanPemesananPelanggan(daftarMenu);
        if (pesanan) riwayatPesanan.push(pesanan);
      } else if (pilihAwal === "2") {
        console.log("\n=== LOGIN STAF/KASIR ===");
        const username = readlineSync.question("Username: ");
        const password = readlineSync.question("Password: ", {
          hideEchoBack: true,
        });
        if (kasir.login(username, password)) userAktif = kasir;
      } else {
        console.log("❌ Pilihan tidak valid.");
      }
    }
  }
}

// Jalankan program
main();

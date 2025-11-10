// File: perpustakaan.js

class Buku {
  #judul;
  #pengarang;

  constructor(judul, pengarang) {
    this.#judul = judul;
    this.#pengarang = pengarang;
  }

  tampilInfo() {
    console.log(`Judul     : ${this.#judul}`);
    console.log(`Pengarang : ${this.#pengarang}`);
  }
}

class Anggota {
  #nama;
  #id_anggota;

  constructor(nama, id_anggota) {
    this.#nama = nama;
    this.#id_anggota = id_anggota;
  }

  pinjamBuku(buku) {
    console.log(`${this.#nama} meminjam buku berikut:`);
    buku.tampilInfo();
  }
}

// === Uji coba ===
const b1 = new Buku("Pemrograman Berorientasi Objek", "Asroni");
const a1 = new Anggota("Andi", 1001);
a1.pinjamBuku(b1);
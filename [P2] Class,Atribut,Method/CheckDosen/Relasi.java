// File: Perpustakaan.java

class Buku {
    private String judul;
    private String pengarang;

    public Buku(String judul, String pengarang) {
        this.judul = judul;
        this.pengarang = pengarang;
    }

    public void tampilInfo() {
        System.out.println("Judul     : " + judul);
        System.out.println("Pengarang : " + pengarang);
    }
}

class Anggota {
    private String nama;
    private int id_anggota;

    public Anggota(String nama, int id_anggota) {
        this.nama = nama;
        this.id_anggota = id_anggota;
    }

    public void pinjamBuku(Buku b) {
        System.out.println(nama + " meminjam buku berikut:");
        b.tampilInfo();
    }
}

public class Perpustakaan {
    public static void main(String[] args) {
        Buku b1 = new Buku("Pemrograman Berorientasi Objek", "Asroni");
        Anggota a1 = new Anggota("Andi", 1001);
        a1.pinjamBuku(b1);
    }
}
public class Mahasiswa {
    private String nama;
    private int nim;

    public Mahasiswa(String nama, int nim) {
        this.nama = nama;
        this.nim = nim;
    }

    public void tampilProfil() {
        System.out.println("Nama: " + nama);
        System.out.println("NIM: " + nim);
    }

    // Program utama untuk uji coba
    public static void main(String[] args) {
        Mahasiswa mhs1 = new Mahasiswa("Andi", 12345);
        mhs1.tampilProfil();
    }
}
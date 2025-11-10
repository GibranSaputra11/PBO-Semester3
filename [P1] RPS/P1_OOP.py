# Program OOP untuk menghitung luas segitiga

class Segitiga: # Membuat class Segitiga
    def init(self, alas, tinggi):
        self.alas = alas
        self.tinggi = tinggi
    
    def hitung_luas(self):
        return 0.5 * self.alas * self.tinggi


# Input dari user
alas = float(input("Masukkan alas segitiga: "))
tinggi = float(input("Masukkan tinggi segitiga: "))

# Membuat objek segitiga
segitiga = Segitiga(alas, tinggi)

# Menghitung dan menampilkan luas
print(f"Luas segitiga adalah: {segitiga.hitung_luas()}")
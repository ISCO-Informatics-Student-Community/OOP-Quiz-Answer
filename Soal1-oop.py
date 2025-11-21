class Mobil:
    def __init__(self, merk, warna, harga):
        self.merk = merk
        self.warna = warna
        self.harga = harga
    
    def mobil_saya(self):
        print(f"Merk: {self.merk}, \nWarna: {self.warna}, \nHarga: {self.harga}")

mobil1 = Mobil("Toyota", "Merah", 200000000)
mobil1.mobil_saya()
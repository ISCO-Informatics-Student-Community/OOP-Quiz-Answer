class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
    
    def perkenalan(self):
        return f"Nama saya {self.nama}, NIM {self.nim}, jurusan {self.jurusan}."
    
mahasiswa1 = Mahasiswa("Alice", "123456", "Informatika")
mahasiswa2 = Mahasiswa("Bob", "654321", "Sistem Informasi")
print(mahasiswa1.perkenalan())
print(mahasiswa2.perkenalan())
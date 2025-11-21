class Kucing:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur
    
    def bersuara(self):
        return f"{self.nama} : Meong meong!"
    
Kucing1 = Kucing("Kitty", 2)
print(Kucing1.bersuara())
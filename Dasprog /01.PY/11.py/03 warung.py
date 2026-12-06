class Menu : # nama class -> SISWA
    def __init__(self,nama,jenis,harga): #construktor
        #atribut
        self.nama = nama
        self.jenis = jenis
        self.harga = harga
    def __repr__(self):
        return f"{self.nama} seharga {self.harga}"
    
class Pesanan:
    def __init__(self,menu,jumlah):
        self.menu = menu
        self.ju
class menu: # nama class -> Sisa
    def __init__(self,nama,jenis,harga):
        self.nama = nama
        self.jenis = jenis
        self.harga= harga
    def __repr__(self):
        return f" {self.nama} seharga {self.harga}"
class pesanan:
    def __init__(self, menu, jumlah):
        self.menu = menu
        self.jumlah = jumlah
    def total_harga(self):
        return self.jumlah * self.menu.harga
    def __repr__(self):
        return f"{self.jumlah} {self.menu.nama} seharga {self.total_harga}"
        
mn1 = menu ("Ayam goreng", "makanan", 15000)
mn2 = menu ("Es teh", "minuman", 3000)
psn1 = pesanan(mn2, 3)
psn2 = pesanan(mn1, 2)
print(psn1)
print(psn2)
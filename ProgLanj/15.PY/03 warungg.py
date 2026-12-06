class Tamu :
    def __init__(self,meja):
        self.meja = meja
        self.sudah_bayar = False
        self.pesanan = []
        
    def pesan(self,pesanan, menu,jumlah):
        pesanan_baru = pesanan (menu,jumlah)
        self.pesanan.append(pesanan_baru)
    
    def total_belanja (self) :
        total = 0
        for p in self.pesanan:
            total += p.total_harga()
        return total
    
    def bayar (self):
        self.sudah_bayar = True
        
    def __repr__(self):
        meja = f"Pelanggan pada meja{self.meja} \n"
        pesanan = f"{len(self.pesanan)} pesanan, total belanja: {self.total_belanja()}\n"
        if self.sudah_bayar:
            bayar = f"sudah di bayar"
        else:
            bayar = "Belum dibayar"
        return meja + pesanan + bayar
nasi_ayam_goreng = menu ("Nasi ayam goreng", "makanan", 15000 )
class siswa: # nama class -> Sisa
    def __init__(self,nama,usia,berat,tinggi):
        self.nama = nama
        self.usia = usia
        self.bb= berat
        self.tb = tinggi
    def __repr__(self):
        return f"{self.nama} berusia {self.usia} tahun dengan berat badan {self.bb}kg dan mempunyai tinggi badan {self.tb} cm"

s1 = siswa("Julian",19,50,176)
s2 = siswa("rony",20, 45, 173)
print(s2)
print(s2)
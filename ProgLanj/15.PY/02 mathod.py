class siswa: # nama class -> Sisa
    def __init__(self,nama,usia,berat,tinggi):
        self.nama = nama
        self.usia = usia
        self.bb= berat
        self.tb = tinggi
    def bmi(self):
        return self.bb/((self.tb/100) ** 2)
    def kategori(self):
        if self.bmi() >= 25:
            return "gemuk"
        elif self.bmi() >= 17:
            return "normal"
        else:
            return "Tidak normal/kurus"
    def __repr__(self):
        s = f"{self.nama} berusia {self.usia} tahun dengan berat badan {self.bb}kg dan mempunyai tinggi badan {self.tb} cm"
        s = s + f" BMI {self.bmi():.2f} dan kategori badan yang {self.kategori()}"

s1 = siswa("Julian",19,50,176)
s2 = siswa("rony",20, 45, 173)
print(s2)
print(s2)
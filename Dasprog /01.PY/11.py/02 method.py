class Siswa : # nama class -> SISWA
    def __init__(self,nama,usia,berat,tinggi): #construktor
        #atribut
        self.nama = nama
        self.usia = usia
        self.bb = berat
        self.tb = tinggi
    def bmi(self):
        return self.bb/((self.tb/100) ** 2)
    def kategori(self):
        if self.bmi() >= 25:
            return "gemuk"
        elif self.bmi() >= 17:
            return "normal"
        return "kurus"
    def __repr__(self):
        s = f"{self.nama} berusia {self.usia} tahun, dengan berat badan {self.bb}kg dan tinggi {self.tb}cm"
        s = s + f" BMI {self.bmi():.2f} dan tergolong {self.kategori()}"
        return s
    
s1 = Siswa("upin",12,35,132)
s2 = Siswa("ehsan",12,40,132)
print(s2)
print(s1)
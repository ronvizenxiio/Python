class Siswa : # nama class -> SISWA
    def __init__(self,nama,usia,berat,tinggi): #construktor
        #atribut
        self.nama = nama
        self.usia = usia
        self.bb = berat
        self.tb = tinggi
    def __repr__(self):
        return f"{self.nama} berusia {self.usia} dengan berat {self.bb}kg dan tinggi {self.tb}cm"

s1 = Siswa("upin",12,35,132) #object
s2 = Siswa("ehsan",12,40,132) #object
print(s2) #mencetak atribut bb pada objek s2

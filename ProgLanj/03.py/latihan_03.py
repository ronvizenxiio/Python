# memeinta input nama mahasiswa dan nilai ujiam (angka 0 - 100)
# menentukan predikat nilai berdasarkan kriteria berikut
# 90-100 = A
# 90-89 = B
# 70-79 = C
# 60-69 = D
# < 60

def input_nilai () :
    while True :
        
            nilai = int(input("masukan nilai ujian"))
            if 0 <= nilai <= 100:
                  return nilai
            else:
                  print("nilai harus antara 0 hingga 100. ulangi")
            exceptValueError: ("1")
print("input harus berupa angka bulat. ulangi")

nama = input("masukan nama")
nilai = input_nilai()
if nilai >= 90:
      predikat = "A"
if nilai >= 80:
      perdikat = "B" 
if nilai >= 70:
      perdikat = "C" 
if nilai >= 60:
      perdikat = "D" 
else:
      predikat = "E"

print(f"\n{nama} anda mendapatkan nilai: {nilai}")
print(f"\n predikat: {predikat}") 
   
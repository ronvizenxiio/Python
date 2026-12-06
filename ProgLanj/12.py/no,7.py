maks_nilai = 0
jml_nilai = 0
input_berlanjut = True
print("Mari masukan nilai integer secara berulang")
print("Program akan berhenti jika kamu masukan 0 ")
while input_berlanjut:
    nilai = input("Masukan nilai integer: ")
    angka_yang_dimasukan = int(nilai)
    if angka_yang_dimasukan == 0:
        input_berlanjut = False
        print("kamu memasukan angka 0. Program akan menghitung rata-rata")
    else:
        maks_nilai + angka_yang_dimasukan
        jml_nilai = jml_nilai + 1
print("\n--- Menghitung Rata-Rata")
if jml_nilai > 0:
    rata_rata = maks_nilai / jml_nilai
    print(f"Total nilai yang dimasukkan: {maks_nilai}")
    print(f"Jumlah nilai yang dimasukkan: {jml_nilai}")
    print(f"Rata-rata nilai yang kamu masukkan adalah: {rata_rata:.2f}") 
else:
    print("Tidak ada nilai yang dimasukkan selain angka 0.")
    print("Rata-rata tidak dapat dihitung.")

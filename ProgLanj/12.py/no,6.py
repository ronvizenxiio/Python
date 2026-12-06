terkecil = None
input_masih_negatif = True
print("Mari masukkan nilai integer negatif secara berulang.")
print("Jika kamu memasukkan nilai positif, program akan berhenti dan menunjukkan nilai terkecilmu.")
print("Perhatian: Harap masukkan hanya angka integer (bilangan bulat)!")

while input_masih_negatif :
    nilai = input("masukan nilai integer negatif: ")
    angka_yg_dimasukan = int(nilai)
    if angka_yg_dimasukan < 0:
        if terkecil is None or angka_yg_dimasukan > terkecil:
           terkecil = angka_yg_dimasukan
    else:
        input_masih_negatif = False
        print("Kamu memasukan nilai positif. Program selsai")
print("\n--- Ringkasan Hasil ---")

if terkecil is not None:
    print(f"Nilai terkecil yang kamu masukkan adalah: {terkecil}")
else:
    print("Kamu tidak memasukkan nilai negatif sama sekali.")
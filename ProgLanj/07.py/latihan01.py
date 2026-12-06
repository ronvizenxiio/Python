total = 0
jumlah = 0
ulang = True

while ulang:
    # lakukan sesuatu
    nilai = int(input("masukan nilai sidee: "))
    if nilai > 0 and nilai <= 100:
        total = total + nilai
        jumlah = jumlah + 1
    elif nilai == 0:
        ulang = False
    else:
        print(f"nilai antara 1 s.d 100")

        

rata_rata = total / jumlah
print(f"rata-rata nilai: {rata_rata:.2f}")
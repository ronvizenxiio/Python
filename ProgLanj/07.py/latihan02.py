n_maks = 0
n_min = 100
ulang = True

while ulang:
    nilai = int(input("masukan nilai (1..100): "))
    if nilai > 0 and nilai <=100:
        n_maks = nilai
    elif nilai > 0 and nilai <= 100:
        n_min = nilai
    else:
        print(f"nilai antara 1 s.d 100")

print(f" nilai max {n_maks} and nilai min {n_min}")
 
nilai_uts = [70,80,76,82,97,72,100]
jumlah_nilai = sum(nilai_uts)
banyak_nilai = len(nilai_uts)

for jumlah_nilai in nilai_uts:
    rata_rata = jumlah_nilai / banyak_nilai
    print("rata-rata nilai adalah= ",{rata_rata})

# kurang rapi dan revisi
ilai_uts = [70,80,76,82,97,72,100]

total = 0
jumlah = len(nilai_uts)

for nilai in nilai_uts:
    total = total + nilai

rerata = total / jumlah
print(f"rata-rata dari nilai uts kamu adalah:  {rerata:.2f}")
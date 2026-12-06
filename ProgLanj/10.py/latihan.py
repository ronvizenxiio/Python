nilai = []
for i in range (5):
    angka = int(input(f"masukan nilai ke - (i + 1): "))
    nilai.append(angka)
rata_rata = sum(nilai)/ len(nilai)
print("rat rata:", rata_rata)
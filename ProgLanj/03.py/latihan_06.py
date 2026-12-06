jumlah = int(input("mauskan jumlah nilai: "))
nilai_list = []
for i in range (jumlah):
    nilai = float(input("masukan nilai ke : "))
    nilai_list.append(nilai)
rata_rata = sum(nilai_list) / jumlah
maksimum = max(nilai_list)
minimum = min(nilai_list)

print(f"rata - rata: {rata_rata}")
print(f"nilai tertinggi:{maksimum}")
print(f"nilai terendah: {minimum}")
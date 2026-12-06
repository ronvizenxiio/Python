nama = input("masukan nama anda: ")
usia = float(input("masukan usia anda: "))

if usia < 1:
    print(f"{nama} gratis masuk")
elif usia <= 5:
    print(f"{nama} harga 10")
elif usia <= 10:
    print(f"{nama} harga 15")
else:
    print(f"{nama} bayar 30")
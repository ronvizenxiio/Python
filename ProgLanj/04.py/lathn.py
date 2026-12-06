tnggi_cm = int(input("masukan tinggi badan lo bro: "))
berat_kg = float(input("masukan berat badan lo bro: "))

tinggi_m = tnggi_cm / 100

bmi = tinggi_m / (berat_kg ** 2)
print(f"\nnbmi anda adalah: {bmi:.2f}")

if bmi > 25:
    print("lo kelebihan berat badan bro")
else:
    print("berat badan lo aman aman aja bro")
tinggi_cm = float(input("Masukkan tinggi badan (dalam cm): "))
berat_kg = float(input("Masukkan berat badan (dalam kg):  "))

# Konversi tinggi ke meter
tinggi_m = tinggi_cm / 100

# Hitung BMI
bmi = berat_kg / (tinggi_m ** 2)

# Tampilkan hasil
print(f"\nBMI Anda adalah: {bmi:.2f}")

# Evaluasi status berat badan
if bmi > 25:
    print("Anda kelebihan berat badan.")
else:
    print("Anda tidak kelebihan berat badan.")
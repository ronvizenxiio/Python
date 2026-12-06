pi = 3.14
r = float(input("Masukkan jari-jari alas kerucut (r): "))
t = float(input("Masukkan tinggi kerucut (t): "))

volume_kerucut = (1/3) * pi * (r**2) * t
print(f"Volume kerucut dengan jari-jari {r} dan tinggi {t} adalah {volume_kerucut:.2f}")

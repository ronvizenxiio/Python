pi = 3.14
r = float(input("Masukkan jari-jari alas silinder (r): "))
t = float(input("Masukkan tinggi silinder (t): "))

volume_silinder = pi * (r**2) * t
print(f"Volume silinder dengan jari-jari {r} dan tinggi {t} adalah {volume_silinder:.2f}")
def hitung_bmi (tinggi_cm, berat_kg):
    tinggi_m = tinggi_cm / 100
    return berat_kg / ( tinggi_m ** 2)

def kategori_bmi (bmi):
    if bmi < 18.5:
        return " kurus cok bulking sana"
    elif bmi < 25:
        return "normal bro"
    elif bmi < 30:
        return " kelebihan si ini"
    else:
        return " lebih bangettt cuttingg sanaaa"
jumlah = int(input("Masukkan jumlah peserta: "))

# Simpan data dalam list
data_peserta = []

for i in range(jumlah):
    print(f"\nPeserta ke-{i+1}")
    nama = input("Nama: ")
    tinggi = float(input("Tinggi (cm): "))
    berat = float(input("Berat (kg): "))
    
    bmi = hitung_bmi(tinggi, berat)
    kategori = kategori_bmi(bmi)
    
    peserta = {
        "nama": nama,
        "bmi": round(bmi, 2),
        "kategori": kategori
    }
    data_peserta.append(peserta)

# Tampilkan data peserta
print("\n====================================")
print("Data BMI Peserta:")
print("Nama     | BMI   | Kategori")
print("-------------------------------")
for p in data_peserta:
    print(f"{p['nama']:<9}| {p['bmi']:<5} | {p['kategori']}")

# Statistik
bmi_list = [p["bmi"] for p in data_peserta]
rata_bmi = sum(bmi_list) / len(bmi_list)

tertinggi = max(data_peserta, key=lambda x: x["bmi"])
terendah = min(data_peserta, key=lambda x: x["bmi"])

# Hitung jumlah per kategori
kategori_count = {"Kurus": 0, "Normal": 0, "Gemuk": 0, "Obesitas": 0}
for p in data_peserta:
    kategori_count[p["kategori"]] += 1

print(f"\nRata-rata BMI: {rata_bmi:.2f}")
print(f"BMI Tertinggi: {tertinggi['nama']} ({tertinggi['bmi']})")
print(f"BMI Terendah: {terendah['nama']} ({terendah['bmi']})")

print("\nJumlah per kategori:")
for k, v in kategori_count.items():
    print(f"{k}: {v}")
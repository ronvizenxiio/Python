# aturan - 1 jam = 3600 detik
# aturan - 1 jam = 60 detik 

# input dari pengguna
total_detik = int(input("masukkan total detik: "))

# hitung jam
jam = total_detik // 3600

# sisa detik setelah diambil jam
sisa_detik = total_detik % 3600

# hitung sisa menit dari sisa detik
menit = sisa_detik // 60

# sisa detik setelah diambil menit
detik = sisa_detik % 60

#tampilkan hasil
print(f"hasil konversi: {jam} jam, {menit} menit, {detik} detik")
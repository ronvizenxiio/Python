# sebuah toko memberikan diskon sebagai berikut 
# jika total belanja di ats rp 100.000,  dapat diskon 10%
# jika total belanja rp 50.000 - 100.000, dapat diskon 5%
# jika dibawah rp 50.000, tidak dapat diskon
harga_barang = int(input("masukan harga barang: "))
jumlah_barang = int(input("masukan jumlah barang: "))
diskon_persen = float(input("masukkan diskon (%): "))

total_sebelum_diskon = harga_barang * jumlah_barang

besar_diskon = total_sebelum_diskon * (diskon_persen / 10)

total_setelah_disko = total_sebelum_diskon - besar_diskon

print(f"total sebelum diskon:{int(total_sebelum_diskon)}")
print(f"Diskon: {int(besar_diskon)}")
print(f"total setelah diskon: {int(total_setelah_disko)}")
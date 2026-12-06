# Ganti nilai variabel usia dan atau sudah_menikah kemudian amati dampaknya

nama = "julian"
umur = 16

sdh_menikah = False
bisa_memilih = umur >= 17 or sdh_menikah
print(f" {nama} dia berumur {umur}")
if bisa_memilih:
    print(f"{nama} sudah bisa memilih pemilu")
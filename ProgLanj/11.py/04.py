daftar_nama = []
lanjut = True
while lanjut :
    nama_siswa = input("masukan nama siswa (ketik  S untuk berhenti): ")
    if nama_siswa == "S" or nama_siswa == "s":
        lanjut = False
    else:
        daftar_nama.append(nama_siswa)
print(daftar_nama)
 
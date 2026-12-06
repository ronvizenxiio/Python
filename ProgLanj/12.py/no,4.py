#Buatlah variabel dengan struktur data yang cocok untuk menampung data anda mencakup:
#Nama
#Jenis kelamin
#Usia
#Domisili (berisi data alamat, rt, rw, dusun, kelurahan/desa, kecamatan)
#Catatan: anda mungkin membutuhkan lebih dari satu jenis struktur data, dan atau struktur data yang satu di dalam struktur data yang lain

domisili = {
    "alamat" : "Jl. Sinar",
    "rt" : "03",
    "rw" : "04",
    "dusun" : "bukit berbunga",
    "kelurahan" : "sempan",
    "kecematan" : " pemali"
}

data_diri = {
    "nama" : "JulianAli Hidayat",
    "jenis kelamin" : "Laki-laki",
    "usia" : 19,
    "domisili" : domisili
}
print("data Diri anda:")
print("Nama:", data_diri["nama"])
print("Jenis Kelamin:", data_diri["jenis kelamin"])
print("Usia:", data_diri["usia"], "tahun")
print("Alamat Lengkap:")
for kunci, nilai in data_diri["domisili"].items():
    print(f"  {kunci.capitalize()}: {nilai}")
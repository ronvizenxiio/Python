nilai = [
    {"nama": "upin" , "uts" : 75},
    {"nama" : "jarjit", "uts" : 64},
    {"nama" : "meimei", "uts" : 90},
    {"nama" : "susanti", "uts" : 82},
    {"nama" : "ehsan", "uts" : 78},
    {"nama" : "zoro", "uts" : 43},
]
nilai_tertinggi = nilai[0]

for siswa in nilai:
    if siswa ["uts"] > nilai_tertinggi["uts"]:
        nilai_tertinggi = siswa
        
print(nilai_tertinggi)


cari = [
    {"nama" : "Upin" , "uts" : 75},
    {"nama" : "jarjit" ,"uts" : 64},
    {"nama" : "meimei" , "uts" : 80},
    {"nama" : "susanti" , "uts" : 82},
    {"nama" : "ehsan" , "uts" : 78},
    {"nama" :"zoro" , "uts" : 43},
]

ttg = cari[0]

for siswa in cari:
    if siswa["uts"]> ttg["uts"]:
     ttg = siswa

print(ttg)


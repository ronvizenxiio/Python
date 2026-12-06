cari = [
    {"nama" : "Upin" , "uts" : 75},
    {"nama" : "jarjit" ,"uts" : 64},
    {"nama" : "meimei" , "uts" : 80},
    {"nama" : "susanti" , "uts" : 82},
    {"nama" : "ehsan" , "uts" : 78},
    {"nama" :"zoro" , "uts" : 43},
]

banyak_data = len(cari)
j = 0

for siswa in cari:
    j = j + siswa["uts"]
rerata = j / banyak_data
print(f"nilai : {rerata:.2f}")
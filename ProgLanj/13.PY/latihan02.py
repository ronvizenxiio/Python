nilai = [
    {"nama": "upin" , "uts" : 75},
    {"nama" : "jarjit", "uts" : 64},
    {"nama" : "meimei", "uts" : 80},
    {"nama" : "susanti", "uts" : 82},
    {"nama" : "ehsan", "uts" : 78},
    {"nama" : "zoro", "uts" : 43},
]
banyak_data = len(nilai)
semua_nilai = 0

for nama in nilai:
    semua_nilai = semua_nilai + nama["uts"]
rata_rata = semua_nilai / banyak_data
        
print(f"rata_rata nya adalaaaaahh:, {rata_rata:.2f}")
    
    

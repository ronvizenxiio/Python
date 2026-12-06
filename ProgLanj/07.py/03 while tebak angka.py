import random
bil = random.randint(1,100) # menghasilkan bil acakpd rentang 1 s.d 100
tebakan_benar = False
tebakan_maks = 7
jum_tebakan = 0 

print("Komputer telah memilih sebuah bilangan secara acak dari 1 s.d 100")
print("silahkan tebak angka tersebut")

while not tebakan_benar and jum_tebakan < tebakan_maks:
    jum_tebakan = jum_tebakan + 1
    print(f" ini adalah tebakan ke- {jum_tebakan} anda")
    tebakan = int(input("masukan tebakan anda: "))
    if bil == tebakan:
        tebakan_benar = True
    elif bil > tebakan: 
        print("tebakan lo kekecilan der")
    else:
        print("tebakan lo kebesaran der")

if tebakan_benar:
    print(f"anjay benar benar")
else:
    print(f"tebakan lo salah, bilangan yang benar tu ini {bil}")
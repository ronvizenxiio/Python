def kuadrat(input):
    hasil = input**2
    return hasil

y = kuadrat(10)
print(y)

def operasi_matematika(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2
    return tambah,kurang,kali,bagi

bilangan1 = int(input('masukan bilangan 1: '))
bilangan2 = int(input('masukan bilangan 2: '))

a,b,c,d = operasi_matematika(bilangan1,bilangan2)
print(f"hasil dari {bilangan1} + {bilangan2} = {a}")
print(f"hasil dari {bilangan1} - {bilangan2} = {b}")
print(f"hasil dari {bilangan1} x {bilangan2} = {c}")
print(f"hasil dari {bilangan1} : {bilangan2} = {d}")

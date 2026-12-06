angka= int(input("masukan bilangan bulat: "))
faktor_list = []
for faktor in range(1, angka+1):
    if angka % faktor == 0:
        faktor_list.append(faktor)
print(f"faktor dari {angka} adalah :{faktor_list} ") 
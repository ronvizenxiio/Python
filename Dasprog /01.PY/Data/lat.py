
def kel_lingkaran(r):
    return 3.14 *2* r
def lu_lingkaran(jarijari):
    return 3.14 * (jarijari**jarijari)
jr = float(input("masukkan jari_jari lingkarang: "))
k_jr = kel_lingkaran(jr)
l_jr = lu_lingkaran(jr)
print(f"diameter 5, jari-jari {jr}, keliling lingkaran {kel_lingkaran(5)}, luas {lu_lingkaran(5)}")

def kel_ling(k):
    return 3.14 * 2 * k
def luas_ling(k):
    return 3.14 * k * k

jari_jari = float(input("Masukkan jari-jari: "))
k_jr = kel_ling(jari_jari)
l_jr = luas_ling(jari_jari)
print(f"Lingkaran dengan jari2 {jari_jari:.0f} memiliki luas {l_jr:0f} dan keliling{k_jr:.2f}")
n = int(input("Masukan sebuah bilangan bulat"))
for i in range(1, n+1):
    spasi = "  "* (n - i)
    bintang = "* "* i
    print(spasi + bintang)
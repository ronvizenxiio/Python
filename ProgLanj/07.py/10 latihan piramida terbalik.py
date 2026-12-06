n = int(input("masukan nilai: "))
for i in range (0, -1):
    spasi = " " * (n - i)
    bintang = "*" * (2 * i - 1)
    print(spasi * bintang)
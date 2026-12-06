n = int(input("Masukan bilangan ganjil: "))
for i in range(1, n +1, 2):
    spasi = (n - i) // 2
    print(" " * spasi + "*" * i)
for i in range(n - 2, 0, -2): 
        spasi = (n - i) // 2
        print(" " * spasi + "*" * i)
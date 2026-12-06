n = int(input("Masukan sebuah bilangan bulat: "))

for i in range(1, n + 1):
    print(" "*(n - i) + "*" * i)

for i in range(1, n + 1):
    print(" "*(n - i) + "*" * (2 * i - 1))
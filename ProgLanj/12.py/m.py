n = int(input("Masukkan bilangan: "))
for i in range(1,n+1,2):
    if n % 2 == 1:
        print(" " * ((n-i) // 1) + "* " * i)
for i in range(n-2,0,-2):
    print(" " * ((n-i) // 1) + "* " * i)
else:
    for i in range(n,0,-1):
        print("* " * i)
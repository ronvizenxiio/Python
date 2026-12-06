def buat_pola(n):
    if not isinstance(n, int) or n <= 0:
        print("Masukkan bilangan bulat positif.")
        return

    if n % 2 == 1:  
        print(f"Pola diamond untuk n = {n}:")
        
        for i in range(1, n + 1, 2):
            spasi = (n - i) // 2
            bintang = i
            print(" " * spasi + "* " * bintang)
        
        for i in range(n - 2, 0, -2):
            spasi = (n - i) // 2
            bintang = i
            print(" " * spasi + "* " * bintang)
    else:  
        print(f"Pola segitiga siku-siku atas kiri untuk n = {n}:")
        for i in range(n, 0, -1):
            print("* " * i)
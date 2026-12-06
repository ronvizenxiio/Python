angka = 0

while angka < 1 or angka > 5:
    angka = int(input("Masukkan angka antara 1 dan 5: "))
    
    if angka < 1 or angka > 5:
        print("Angka tidak valid. Coba lagi ya!")

print(f"Terima kasih, kamu memilih angka: {angka}")
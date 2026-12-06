nilai_negatif = []
while True:
    try:
        nilai = int(input("Masukkan nilai negatif (atau nilai positif untuk berhenti): "))
        
        if nilai < 0:
            nilai_negatif.append(nilai)
        else:
            break
    except ValueError:
        print("Input tidak valid. Harap masukkan bilangan bulat.")

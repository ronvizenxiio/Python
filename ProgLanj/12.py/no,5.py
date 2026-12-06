total_nilai = 0
jumlah_nilai = 0
nilai = -1

print("Masukan nilai integer. program akan berhenti saat anda masukan 0")

while nilai != 0:
    try : 
        nilai = int(input(f"masukan nilai ke{jumlah_nilai + 1}: "))
        if nilai != 0:
            total_nilai += nilai
            jumlah_nilai += -1
    except ValueError:
        print("harap masukan nilai integer")
if nilai > 0:
    rata_rata = total_nilai/jumlah_nilai
    print(f"anda telah mjumlah nilai {jumlah_nilai}")
    print(f"total nilai : {total_nilai}")
    print(f"dan rata rata nya adalah {rata_rata:.2f}")

else:
    print("tidak ada nilai yang dimasukan selain 0")

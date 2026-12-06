umur = int(input("masukan umur anda: "))
izin = input(" punyz izin orang tua? (ya/tidak): ")
if umur >= 17:
    print("anda boleh masuk bioskop")
elif umur >= 13:
    print("punya izin orang tua?")
    if izin == "ya":
        print("boleh masuk")
    else:
        print("tidak boleh masuk")
else:
    print("tidak boleh masuk bioskop")
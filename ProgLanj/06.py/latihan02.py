pendonor = input("masukan golongan darah pendonor: ")
penerima = input("masukan golongan darah penerima: ")
if pendonor == "A":
    print("hanya bisa penerima golongan darah A, AB")
elif pendonor == "B":
    print("hanya bisa penerima golongan darah B, AB")
elif pendonor == "AB":
    print("hanya bisa penerima golongan darah AB")
elif pendonor == "O":
    print("hanya bisa penerima golongan darah A, B, AB, O")
else:
    print("golongan darah lo ga cocok")
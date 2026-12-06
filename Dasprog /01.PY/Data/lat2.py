def b_don(pendonor,penerima):
    boleh = False
    if pendonor == "A":
        boleh = penerima == "A" or penerima == "AB"
    elif pendonor == "B":
        boleh = penerima in ["B","AB"]
    elif pendonor == "AB":
        boleh = penerima == "AB"
    elif pendonor == "O":
        boleh = True
    return boleh
def b_don1(pendonor,penerima):
    aturan = {
        "A" : ["A", "AB"],
        "B" : ["B","AB"],
        "AB" : ["AB"],
        "O" : ["A","AB","B","O"]
    }
    boleh = penerima in aturan[pendonor]
    return boleh

print(b_don1("O","AB"))
print(b_don1("AB","O"))
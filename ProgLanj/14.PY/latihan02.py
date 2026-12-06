def pendonor (donor,penerima):
    boleh = False
    if donor == "A":
        boleh = penerima == "A" or penerima == "AB"
    elif donor == "B":
        boleh = penerima in ["B","AB"]
    elif donor == "AB":
        boleh == penerima == "AB"
    elif donor == "O":
        boleh = True
    return boleh

def pendonor2 (donor, penerima):
    aturan = {
        "A" : ["A","AB"],
        "B" : ["B","AB"],
        "AB" : ["AB"],
        "O" : ["A","B","AB","O"]
    }
    boleh = penerima in aturan[donor]
    return boleh
print(pendonor2("O","AB"))
print(pendonor2("AB","O"))
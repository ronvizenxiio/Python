pendonor = input("golongan darah pendonor: ")
penerima = input("golongan darah penerima: ")

boleh_donor = False

if penerima == "AB" or pendonor == "O":
    boleh_donor = True
elif pendonor == "A" and penerima == "A":
    boleh_donor = True
elif pendonor == "B" and penerima == "B":
    boleh_donor = True

if boleh_donor:
    print(f"Donor dari {pendonor} ke {penerima} di perbolehkan ")
else:
    print(f"Donor dari {pendonor} ke {penerima} tidak di perbolehkan ")
upin = {
    "nama" : "roni samudra",
    "usia" : 21,
    "instansi" : "IPB",
    "HOBI" : "MANCING" ,
}; 

#cara 1
for i in upin:
    print(i)

#cara 2
for i,v in upin.items () :
    print(f"key {i} pada dictionary bernilai {v}")
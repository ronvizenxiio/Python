def nilai_akhir(tgs,uts,uas):
    na = 0.3 * tgs + 0.3 * uts + 0.4 * uas
    return na
nilai_julian = nilai_akhir(80,80,75)
print("Nilai julian", nilai_julian)
print("Nilai sulton", nilai_akhir(90,70,80))
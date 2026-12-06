#cth fungsi memanggil fungsi lain

def nilai_akhir(tgs,uts,uas):
    na = 0.3*tgs+0.3*uts+0.4*uas
    return na

def grade(tgs,uts,uas):
    na = nilai_akhir(tgs,uts,uas)
    if na >= 90:
        grade = "A"
    elif na >= 70:
        grade = "B"
    elif na >= 55:
        grade = "C"
    else:
        grade = "D"
    return grade

grade_upin = grade(67,80,90)

print("grade upin", grade_upin)

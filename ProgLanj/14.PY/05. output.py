def nilai_akhir(tgs,uts,uas):
    na = 0.3 * tgs + 0.3 * uts + 0.4 * uas
    return na

def grade(tgs, uts, uas):
    na = nilai_akhir(tgs,uts,uas)
    if na >= 85:
        grade = "A"
    if na >= 70:
        grade = "B"
    if na >= 55:
        grade ="C"
    else:
        grade = "D"
    return grade
grade_julian = grade(80,80,75)
print("Nilai julian", grade_julian)
print("Nilai sulton", grade(90,70,80))
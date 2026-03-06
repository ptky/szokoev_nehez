import sorozat1

def beker():
    szam1 = int(input("Add meg az első számot: "))
    new_num = check_num(szam1)
    szam1 = new_num
    szam2 = int(input("Add meg a második számot: "))
    new_num = check_num(szam2)
    szam2 = new_num

    if szam1 > szam2:
        a = szam1
        szam1 = szam2
        szam2 = a
        print(f"Changed number order from {szam2}-{szam1} to {szam1}-{szam2}")

    return szam1,szam2

def check_num(evszam:int,min=1582):
    while evszam < min:
        evszam = int(input("Hibás szám! Add meg újra: "))
    return evszam


szam1,szam2 = beker()

data = sorozat1.test_data(szam1,szam2)

sorozat1.kiir(lista=data,sortores=5)
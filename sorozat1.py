def eldont(szam:int):
    if (szam%4 == 0 and szam%100 != 0) or szam%400 == 0:
        return True
    return False

def test_data(szam1,szam2):
    lista = []
    for i in range(szam1,szam2+1):
        test = eldont(i)
        if test == True:
            lista.append(i)
    return lista



def kiir(lista,sortores):
    if len(lista) == 0:
        print("Nem találtam szökőévet.")
    else:
        print(f"Összesen {len(lista)}db szökőévet találtam: ")
        for i in range(len(lista)):
            if (i+1) % sortores == 0:
                print(lista[i])
            elif i == len(lista)-1:
                print(lista[i])
            else:
                print(lista[i],end="*")

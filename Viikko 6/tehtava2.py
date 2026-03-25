import random


# Funktio saa parametrina nopan tahkojen määrän
def heita_noppaa(tahkot):
    return random.randint(1, tahkot)


# Pääohjelma
tahkot = int(input("Anna nopan tahkojen määrä: "))

while True:
    tulos = heita_noppaa(tahkot)
    print(tulos)

    if tulos == tahkot:
        break
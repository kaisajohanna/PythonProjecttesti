import random


# Parametriton funktio, joka palauttaa nopan silmäluvun 1–6
def heita_noppaa():
    return random.randint(1, 6)


# Pääohjelma
while True:
    tulos = heita_noppaa()
    print(tulos)

    if tulos == 6:
        break
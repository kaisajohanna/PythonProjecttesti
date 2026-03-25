# Funktio, joka laskee listan lukujen summan
def laske_summa(lista):
    return sum(lista)

# Pääohjelma
luvut = [1, 2, 3, 4, 5]

tulos = laske_summa(luvut)
print("Listan lukujen summa on:", tulos)
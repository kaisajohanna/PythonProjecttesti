def lisa(a, b):
    return a + b

def vahenna(a, b):
    return a - b

def kerro(a, b):
    return a * b

def jako(a, b):
    if b == 0:
        return None
    else:
        return a / b

while True:
    print("\nValitse toiminto:")
    print("1 - Yhteenlasku")
    print("2 - Vähennyslasku")
    print("3 - Kertolasku")
    print("4 - Jakolasku")
    print("0 - Lopeta")

    valinta = input("Valintasi: ")

    if valinta == "0":
        print("Ohjelma lopetetaan.")
        break

    elif valinta in ("1", "2", "3", "4"):
        try:
            luku1 = float(input("Anna ensimmäinen luku: "))
            luku2 = float(input("Anna toinen luku: "))
        except ValueError:
            print("Virheellinen syöte! Anna numeroita.")
            continue

        if valinta == "1":
            tulos = lisa(luku1, luku2)
        elif valinta == "2":
            tulos = vahenna(luku1, luku2)
        elif valinta == "3":
            tulos = kerro(luku1, luku2)
        elif valinta == "4":
            tulos = jako(luku1, luku2)
            if tulos is None:
                print("Nollalla ei voi jakaa.")
                continue

        print("Tulos:", tulos)

    else:
        print("Virheellinen valinta, yritä uudelleen.")
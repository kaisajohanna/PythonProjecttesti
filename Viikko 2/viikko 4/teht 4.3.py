luvut = []

while True:
    syote = input("Anna luku (tyhjä lopettaa): ")

    if syote == "":
        break

    luku = float(syote)
    luvut.append(luku)

if len(luvut) > 0:
    print("Pienin luku:", min(luvut))
    print("Suurin luku:", max(luvut))
else:
    print("Lukuja ei annettu.")
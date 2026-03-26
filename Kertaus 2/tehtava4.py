def kuusi(koko):
    print("Tämä on kuusi!")

    for i in range(koko):
        print( " " * (koko-i) + "*" * (2 * i - 1))

    print( " " * (koko - 1) + "*")

kuusi(5)
nimi = input("Kerro nimesi: ")

if nimi == "Matti":
    print("Seuraava, kiitos!")
else:
    maara = int(input("Montako keittoannosta? "))
    hinta = maara * 5.90
    print("Kokonaishinta on", hinta)
    print("Seuraava, kiitos!")
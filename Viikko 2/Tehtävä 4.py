leiviskat=float(input("Anna leiviskat: "))
naulat=float(input("Anna naulat: "))
luodit=float(input("Anna luodit: "))

luoti_grammoina = 13.3
naula_grammoina = 32 * luoti_grammoina
leiviska_grammoina = 20 * naula_grammoina

massa_grammoina = (leiviskat * leiviska_grammoina + naulat * naula_grammoina + luodit * luoti_grammoina)

kilot = int(massa_grammoina // 1000)
grammat = massa_grammoina % 1000

print(f"{kilot} kilogrammaa,7"
      f" ja {grammat} grammaa.")

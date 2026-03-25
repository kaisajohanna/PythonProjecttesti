import math

# Funktio pizzan yksikköhinnan laskemiseen (€/m²)
def pizzan_yksikkohinta(halkaisija_cm, hinta_euroina):
    sade_m = (halkaisija_cm / 2) / 100  # muunnetaan säde metreiksi
    pinta_ala = math.pi * sade_m ** 2   # ympyrän pinta-ala
    return hinta_euroina / pinta_ala

# Pääohjelma
# Pizza 1
h1 = float(input("Anna pizzan 1 halkaisija (cm): "))
p1 = float(input("Anna pizzan 1 hinta (€): "))

# Pizza 2
h2 = float(input("Anna pizzan 2 halkaisija (cm): "))
p2 = float(input("Anna pizzan 2 hinta (€): "))

# Lasketaan yksikköhinnat
y1 = pizzan_yksikkohinta(h1, p1)
y2 = pizzan_yksikkohinta(h2, p2)

print(f"Pizza 1 yksikköhinta: {y1:.2f} €/m²")
print(f"Pizza 2 yksikköhinta: {y2:.2f} €/m²")

# Verrataan
if y1 < y2:
    print("Pizza 1 antaa paremman vastineen rahalle.")
elif y2 < y1:
    print("Pizza 2 antaa paremman vastineen rahalle.")
else:
    print("Pizzat ovat yhtä edullisia.")
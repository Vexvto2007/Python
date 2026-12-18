temperature = float(input("Veuillez noter la temperature en degres: "))

print(f"Voici la temperature en Fahrenheit : {temperature * 9 / 5 + 32}°F")

#exo 4
temp1 = float(input("Veuiller mettre la premiere temperature :"))
temp2 = float(input("Veuiller mettre la deuxieme temperature :"))
temp3 = float(input("Veuiller mettre la troisieme temperature :"))

print(f"Voici la moyenne des 3 temperature {temp1 + temp2 + temp3 / 3 :.1f}")
#exo 5

seconde = int(input("Veuiller ecrire une durer en seconde : "))
heure = int(seconde // 3600)
minute = int(seconde%3600//60)
sec = int(seconde % 60)


print(f"{heure} h {minute} min {sec} s ")
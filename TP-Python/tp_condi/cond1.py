#%%
nombre = int(input("Veuillez rentrer un nombre : "))

if nombre % 2 == 0:
    print("Le nombre est pair")
else:
    print("Le nombre est impair")



#%%
#exo 2
temp1 = float(input("Veuiller rentrer la premiere temperature : "))
temp2 = float(input("Veuiller rentrer la deuxieme temperature : "))
temp3 = float(input("Veuiller rentrer la troisieme temperature : "))

plus_elevee = temp1

if temp2 > plus_elevee:
    temp2 = temp2
if temp3 > plus_elevee:
    plus_elevee = temp3

print(f"La temperature la plus eleve est : {plus_elevee}°C")
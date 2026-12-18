#%%
temp = float(input("Veuiller rentrer la temperature : "))
humi = int(input("Veuiller rentrer le pourcentage d'humidite : "))

if (19 <= temp <= 24) and (40 <= humi <= 60) :
    print("La salle est confortable")
elif (humi < 40 or humi > 60) and (temp < 19 or temp > 24):
    print("Les deux pose probleme")
elif (temp < 19 or temp > 24) :
    print("La temperature pose le probleme")
elif (humi < 40 or humi > 60) :
    print("L'humidite pose le probleme")


# %%

#%%
#ex6

anne = int(input("Veuiller rentrer une annee : "))

if(anne % 4 == 0 and not anne % 100 == 0) or anne % 400 == 0 :
    print("C'est une anne bisextile")
else:
    print("Ce n'est pas une annee bisextile")

# %%

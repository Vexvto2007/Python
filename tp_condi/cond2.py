#%%
temp = float(input("Veuiller rentrer une temperature : "))

if temp < 0 :
    print("Gel")
elif  temp <= 25:
    print("Normal")
elif temp <= 35:
    print("Chaud")
else:
    print("Canicule")


#%%
batterie = int(input("Veuiller rentrer votre pourcentage de batterie : "))

if batterie >= 80 and batterie <= 100  :
    print("La batterie est pleine")
elif batterie >= 30 and batterie < 80  :
    print("La batterie est moyenne")
elif batterie >= 10 and batterie < 30  :
    print("La batterie est faible")
elif batterie < 10 :
    print("Etat critique")
else:
    print("Valeur invalide") 
# %%
batterie = int(input("Veuiller rentrer votre pourcentage de batterie : "))

if not  (0<= batterie <= 100)  :
    print("Valeur invalide")
elif batterie >= 80   :
    print("La batterie est pleine")
elif batterie >= 30 and batterie < 80  :
    print("La batterie est moyenne")
elif batterie >= 10 and batterie < 30  :
    print("La batterie est faible")
elif batterie < 10 :
    print("Etat critique")
 
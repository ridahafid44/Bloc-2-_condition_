prix=int(input("entrer le prix au compteur : "))
heure=int(input("entrer l'heure (0 à 23) : "))
prix1 =prix * 1.5
if prix <= 0 or heure <= 0 :
    print("erreur")
else:
    if heure >= 24:
        print("erreur")
    elif heure >= 20 or heure <= 6:
        print("le prix est : ", prix1 , "dh")
    else:
        print("le prix est : ", prix , "dh")
    
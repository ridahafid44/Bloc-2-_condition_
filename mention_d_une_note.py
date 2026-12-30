n=float(input("entrer votre note: "))
if n < 0 or n> 20:
    print("note invalide")
elif n < 10 :
    print("Non admis")
elif n >= 10 and n <12:
    print("Passable")
elif n >= 12 and n<14:
    print("Assez bien")
elif n>=14 and n < 16:
    print("bien")
else:
    print("Tres bien")
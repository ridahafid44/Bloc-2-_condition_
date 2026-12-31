n=int(input("Premier nombre :"))
n1=int(input("Deuxième nombre :"))
n2=int(input("troisiem nombre : "))
if n > 0 and n1 > 0 and n2 > 0 :
    print("Positif")
elif n > 0 and n1 < 0 and n2 < 0 :
    print("positif")
elif n < 0 and n1 > 0 and n2 < 0 :
    print("positif")
elif n < 0 and n1 < 0 and n2 > 0 :
    print("positif")
elif n == 0 or n1 == 0 or n2 == 0 :
    print("nul")
else:
    print("négatif")

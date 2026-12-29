n=int(input("Premier nombre :"))
n1=int(input("Deuxième nombre :"))
if n < 0 and n1 < 0:
    print("Produit positif")
elif (n < 0 and n1 > 0 )or (n > 0 and n1 < 0):
    print("Produit négatif")
elif n < 0 and n1 < 0 :
    print("Produit positif")
elif n==0 or n1 ==0:
    print("null")
     

    
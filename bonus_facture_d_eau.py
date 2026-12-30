eau=float(input("entrer"))
if eau <= 6 :
    prix= eau * 2
    print ("le prix est : " , prix , "DH")
elif eau > 6 and eau <=14 :
    v = ( eau - 6) * 5
    prix = 12 + v
    print("le prix est : ", prix, "DH")
elif eau > 14 :
    v1 = ( eau - 20 ) * 8
    prix = v1 + 82
    print("le prix est : " , prix , "DH")

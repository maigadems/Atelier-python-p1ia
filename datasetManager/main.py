#Partie 1
#Q3
print ("Veuillez donner les métadonnées du dataset")
nom = input("donner le nom : ")
domaine = input("donner le domaine : ")
lignes = input("donner le nombre de lignes : ")
lignes = int(lignes)
colonnes = input("donner le nombre de colonnes : ")
colonnes = int(colonnes)
taille_Mo = input ("donner la taille en Mo : ")
taille_Mo = int(taille_Mo)
format_dts = input("preciser le format : ")
public = input("est elle public. repondre true pour vraie ou false pour faux : ")


print ("\nVoici les données renseignées par l'utilisateur")
print (f"nom : {nom}")
print (f"domaine : {domaine}")
print (f"nbr de lignes : {lignes}")
print (f"nbr de colonnes : {colonnes}")
print (f"tailles : {taille_Mo:.2f} Mo" )
print (f"format : {format_dts}")
print (f"public : {public}")

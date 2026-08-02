#Q7
DOMAINES = ("Santé","Finance","Agriculture","Transport","Education")

#Q5
while True :
    print ("========================================")
    print ("1.Ajouter un dataset")
    print ("2.Afficher les datasets")
    print ("3.Rechercher")
    print ("4.Quitter")
    print ("========================================")

    reponse = input ()
    reponse = int(reponse)

    if reponse == 1 :
        #Q3
        print ("Veuillez donner les métadonnées du dataset")
        nom = input("donner le nom : ")
        while True :
            domaine = input("donner le domaine : ")
            if domaine in DOMAINES :
                break
            else :
                print ("le domaine choisi n'est pas autorisé.")
                a = input ("appuyer sur entrer pour réessayer")
        lignes = input("donner le nombre de lignes : ")
        lignes = int(lignes)
        colonnes = input("donner le nombre de colonnes : ")
        colonnes = int(colonnes)
        taille_Mo = input ("donner la taille en Mo : ")
        taille_Mo = int(taille_Mo)
        format_dts = input("preciser le format : ")
        public = input("est elle public. repondre true pour vraie ou false pour faux : ")

        #Q6
        dataset = {
            "nom" : nom,
            "domaine" : domaine,
            "lignes" : lignes,
            "colonnes" : colonnes,
            "taille_Mo" : taille_Mo,
            "format_dts" : format_dts,
            "public" : public,
        }

        #Q4
        print ("\nVoici les données renseignées par l'utilisateur")
        print (f"nom : {nom}")
        print (f"domaine : {domaine}")
        print (f"nbr de lignes : {lignes}")
        print (f"nbr de colonnes : {colonnes}")
        print (f"tailles : {taille_Mo:.2f} Mo" )
        print (f"format : {format_dts}")
        print (f"public : {public}")

    elif reponse == 2 :
        print ("Reponse = 2")
    elif reponse == 3 :
        print ("Reponse = 3")
    elif reponse == 4 :
        break
    else :
        print ("Reponse invalide veullez réessayer")

    a = input("Appuyer sur entrer pour continuer")


print("A bientot !")

from interface.affichage import afficher_dataset, afficher_datasets

#Q7
DOMAINES = ("Santé","Finance","Agriculture","Transport","Education")
#Q9
datasets = []

#Q13
class DatasetIntrouvableError(Exception):
    pass

#Q13
def saisir_entier(message) :
    while True :
        valeur = input(message)
        try :
            return int(valeur)
        except ValueError :
            print ("Valeur invalide : veuillez saisir un nombre entier.")

#Bonus : détection des doublons
def nom_existe(nom, exclure_index=None) :
    for i, ds in enumerate(datasets) :
        if i != exclure_index and ds["nom"] == nom :
            return True
    return False

def saisir_metadonnees_dataset(exclure_index=None) :
    while True :
        nom = input("donner le nom : ")
        if nom_existe(nom, exclure_index) :
            print (f"Un dataset nommé '{nom}' existe déjà. Veuillez choisir un autre nom.")
        else :
            break
    #Q8
    while True :
        domaine = input("donner le domaine : ")
        if domaine in DOMAINES :
            break
        else :
            print ("le domaine choisi n'est pas autorisé.")
            input ("appuyer sur entrer pour réessayer")
    lignes = saisir_entier("donner le nombre de lignes : ")
    colonnes = saisir_entier("donner le nombre de colonnes : ")
    taille_Mo = saisir_entier("donner la taille en Mo : ")
    format_dts = input("preciser le format : ")
    public = input("est elle public. repondre true pour vraie ou false pour faux : ")

    return {
        "nom" : nom,
        "domaine" : domaine,
        "lignes" : lignes,
        "colonnes" : colonnes,
        "taille_Mo" : taille_Mo,
        "format_dts" : format_dts,
        "public" : public,
    }

#Q3
def ajouter_dataset() :
    print ("Veuillez donner les métadonnées du dataset")
    dataset = saisir_metadonnees_dataset()
    #Q9
    datasets.append(dataset)

    #Q4
    print ("\nVoici les données renseignées par l'utilisateur")
    print (f"nom : {dataset['nom']}")
    print (f"domaine : {dataset['domaine']}")
    print (f"nbr de lignes : {dataset['lignes']}")
    print (f"nbr de colonnes : {dataset['colonnes']}")
    print (f"tailles : {dataset['taille_Mo']:.2f} Mo" )
    print (f"format : {dataset['format_dts']}")
    print (f"public : {dataset['public']}")

def trier_dataset() :
    print ("Trier les datasets par :")
    print ("1.Nom")
    print ("2.Domaine")
    print ("3.Nombre de lignes")
    print ("4.Nombre de colonnes")
    print ("5.Taille")
    choix_tri = saisir_entier("")

    if choix_tri == 1 :
        datasets.sort(key=lambda d: d["nom"])
        print ("Datasets triés par nom.")
    elif choix_tri == 2 :
        datasets.sort(key=lambda d: d["domaine"])
        print ("Datasets triés par domaine.")
    elif choix_tri == 3 :
        datasets.sort(key=lambda d: d["lignes"])
        print ("Datasets triés par nombre de lignes.")
    elif choix_tri == 4 :
        datasets.sort(key=lambda d: d["colonnes"])
        print ("Datasets triés par nombre de colonnes.")
    elif choix_tri == 5 :
        datasets.sort(key=lambda d: d["taille_Mo"])
        print ("Datasets triés par taille.")
    else :
        print ("Reponse invalide veullez réessayer")

def rechercher_dataset() :
    print ("Recherche d'un dataset")
    recherche = input("donner le nom du dataset à rechercher : ")
    try :
        trouve = False
        n = 1
        for ds in datasets:
            if recherche in ds["nom"] :
                afficher_dataset(ds, n)
                trouve = True
            n = n+1
        if not trouve :
            raise DatasetIntrouvableError(f"Aucun dataset ne correspond à '{recherche}'")
    except DatasetIntrouvableError as e :
        print (e)

def modifier_dataset() :
    print ("Modification d'un dataset")
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        afficher_datasets(datasets)
        index = saisir_entier("donner le numéro du dataset à modifier : ")
        if index >= 1 and index <= len(datasets) :
            print ("Veuillez donner les nouvelles métadonnées du dataset")
            datasets[index-1] = saisir_metadonnees_dataset(exclure_index=index-1)
            print ("Dataset modifié avec succès")
        else :
            print ("Numéro invalide")

def supprimer_dataset() :
    print ("Suppression d'un dataset")
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        afficher_datasets(datasets)
        index = saisir_entier("donner le numéro du dataset à supprimer : ")
        if index >= 1 and index <= len(datasets) :
            #Bonus : confirmation avant suppression
            afficher_dataset(datasets[index-1])
            confirmation = input("Confirmez-vous la suppression de ce dataset ? (o/n) : ")
            if confirmation.strip().lower() in ("o", "oui") :
                datasets.pop(index-1)
                print ("Dataset supprimé avec succès")
            else :
                print ("Suppression annulée")
        else :
            print ("Numéro invalide")

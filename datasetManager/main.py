import csv

#Q7
DOMAINES = ("Santé","Finance","Agriculture","Transport","Education")
#Q9
datasets = []

FICHIER_CSV = "datasets.csv"
CHAMPS = ["nom","domaine","lignes","colonnes","taille_Mo","format_dts","public"]

#Q13
class DatasetIntrouvableError(Exception):
    pass

class FichierVideError(Exception):
    pass

#Q13
def saisir_entier(message) :
    while True :
        valeur = input(message)
        try :
            return int(valeur)
        except ValueError :
            print ("Valeur invalide : veuillez saisir un nombre entier.")

def saisir_metadonnees_dataset() :
    nom = input("donner le nom : ")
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

def afficher_menu() :
    print ("========================================")
    print ("1.Ajouter un dataset")
    print ("2.Afficher les datasets")
    print ("3.Trier")
    print ("4.Rechercher")
    print ("5.Modifier")
    print ("6.Supprimer")
    print ("7.Statistiques")
    print ("8.Sauvegarder dans datasets.csv")
    print ("9.Recharger depuis datasets.csv")
    print ("10.Quitter")
    print ("========================================")
    return input ()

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

def afficher_datasets() :
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        n = 1
        for ds in datasets:
            print (f"===Datasets {n}===")
            n = n+1
            for cle,valeur in ds.items() :
                print (f"{cle} : {valeur}")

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
                print (f"===Datasets {n}===")
                for cle,valeur in ds.items() :
                    print (f"{cle} : {valeur}")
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
        afficher_datasets()
        index = saisir_entier("donner le numéro du dataset à modifier : ")
        if index >= 1 and index <= len(datasets) :
            print ("Veuillez donner les nouvelles métadonnées du dataset")
            datasets[index-1] = saisir_metadonnees_dataset()
            print ("Dataset modifié avec succès")
        else :
            print ("Numéro invalide")

def supprimer_dataset() :
    print ("Suppression d'un dataset")
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        afficher_datasets()
        index = saisir_entier("donner le numéro du dataset à supprimer : ")
        if index >= 1 and index <= len(datasets) :
            datasets.pop(index-1)
            print ("Dataset supprimé avec succès")
        else :
            print ("Numéro invalide")

def statistiques() :
    print ("Statistiques")
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        nb_datasets = len(datasets)
        total_lignes = sum(ds["lignes"] for ds in datasets)
        moyenne_colonnes = sum(ds["colonnes"] for ds in datasets) / nb_datasets
        nb_publics = sum(1 for ds in datasets if ds["public"].strip().lower() == "true")
        nb_prives = nb_datasets - nb_publics
        nb_csv = sum(1 for ds in datasets if ds["format_dts"].strip().lower() == "csv")
        nb_json = sum(1 for ds in datasets if ds["format_dts"].strip().lower() == "json")

        print (f"Nombre de datasets : {nb_datasets}")
        print (f"Nombre total de lignes : {total_lignes}")
        print (f"Nombre moyen de colonnes : {moyenne_colonnes:.0f}")
        print (f"Datasets publics : {nb_publics}")
        print (f"Datasets privés : {nb_prives}")
        print (f"Nombre de datasets au format CSV : {nb_csv}")
        print (f"Nombre de datasets au format JSON : {nb_json}")
        print ("Répartition par domaine")
        for domaine in DOMAINES :
            nb_domaine = sum(1 for ds in datasets if ds["domaine"] == domaine)
            print (f"  o {domaine} : {nb_domaine}")

def sauvegarder() :
    with open(FICHIER_CSV, "w", newline="", encoding="utf-8") as f :
        writer = csv.DictWriter(f, fieldnames=CHAMPS)
        writer.writeheader()
        for ds in datasets :
            writer.writerow(ds)
    print (f"Données sauvegardées dans {FICHIER_CSV}")

def recharger() :
    try :
        datasets_charges = []
        with open(FICHIER_CSV, "r", newline="", encoding="utf-8") as f :
            reader = csv.DictReader(f)
            if reader.fieldnames is None :
                raise FichierVideError(f"Le fichier {FICHIER_CSV} est vide.")
            for ligne in reader :
                ligne["lignes"] = int(ligne["lignes"])
                ligne["colonnes"] = int(ligne["colonnes"])
                ligne["taille_Mo"] = int(ligne["taille_Mo"])
                datasets_charges.append(ligne)
        datasets.clear()
        datasets.extend(datasets_charges)
        print (f"Données rechargées depuis {FICHIER_CSV}")
        afficher_datasets()
    except FileNotFoundError :
        print (f"Le fichier {FICHIER_CSV} n'existe pas encore. Veuillez d'abord sauvegarder.")
    except FichierVideError as e :
        print (e)
    except ValueError :
        print (f"Le fichier {FICHIER_CSV} contient des données invalides (nombre attendu). Rechargement annulé.")

#Q5
def main() :
    while True :
        reponse = afficher_menu()

        if reponse == "1" :
            ajouter_dataset()
        elif reponse == "2" :
            print ("Affichage des datasets")
            afficher_datasets()
        elif reponse == "3" :
            trier_dataset()
        elif reponse == "4" :
            rechercher_dataset()
        elif reponse == "5" :
            modifier_dataset()
        elif reponse == "6" :
            supprimer_dataset()
        elif reponse == "7" :
            statistiques()
        elif reponse == "8" :
            sauvegarder()
        elif reponse == "9" :
            recharger()
        elif reponse == "10" :
            break
        else :
            print ("Reponse invalide veullez réessayer")

        input("Appuyer sur entrer pour continuer")

    print("A bientot !")

if __name__ == "__main__" :
    main()

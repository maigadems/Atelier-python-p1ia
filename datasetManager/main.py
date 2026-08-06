from interface.menu import afficher_menu
from interface.affichage import afficher_datasets
from datasets.gestion import (
    datasets,
    ajouter_dataset,
    trier_dataset,
    rechercher_dataset,
    modifier_dataset,
    supprimer_dataset,
)
from datasets.statistiques import statistiques
from stockage import csv_manager, json_manager

def recharger(charges) :
    if charges is not None :
        datasets.clear()
        datasets.extend(charges)
        afficher_datasets(datasets)

#Q5
def main() :
    while True :
        reponse = afficher_menu()

        if reponse == "1" :
            ajouter_dataset()
        elif reponse == "2" :
            print ("Affichage des datasets")
            afficher_datasets(datasets)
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
            csv_manager.sauvegarder_csv(datasets)
        elif reponse == "9" :
            recharger(csv_manager.charger_csv())
        elif reponse == "10" :
            json_manager.sauvegarder_json(datasets)
        elif reponse == "11" :
            recharger(json_manager.charger_json())
        elif reponse == "12" :
            break
        else :
            print ("Reponse invalide veullez réessayer")

        input("Appuyer sur entrer pour continuer")

    print("A bientot !")

if __name__ == "__main__" :
    main()

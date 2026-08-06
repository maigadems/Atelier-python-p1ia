import csv

FICHIER_CSV = "data/datasets.csv"
CHAMPS = ["nom","domaine","lignes","colonnes","taille_Mo","format_dts","public"]

#Q13
class FichierVideError(Exception):
    pass

def sauvegarder_csv(datasets) :
    with open(FICHIER_CSV, "w", newline="", encoding="utf-8") as f :
        writer = csv.DictWriter(f, fieldnames=CHAMPS)
        writer.writeheader()
        for ds in datasets :
            writer.writerow(ds)
    print (f"Données sauvegardées dans {FICHIER_CSV}")

def charger_csv() :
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
        print (f"Données rechargées depuis {FICHIER_CSV}")
        return datasets_charges
    except FileNotFoundError :
        print (f"Le fichier {FICHIER_CSV} n'existe pas encore. Veuillez d'abord sauvegarder.")
        return None
    except FichierVideError as e :
        print (e)
        return None
    except ValueError :
        print (f"Le fichier {FICHIER_CSV} contient des données invalides (nombre attendu). Rechargement annulé.")
        return None

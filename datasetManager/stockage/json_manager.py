import json

from stockage.csv_manager import FichierVideError

FICHIER_JSON = "data/datasets.json"

def sauvegarder_json(datasets) :
    with open(FICHIER_JSON, "w", encoding="utf-8") as f :
        json.dump(datasets, f, ensure_ascii=False, indent=2)
    print (f"Données sauvegardées dans {FICHIER_JSON}")

def charger_json() :
    try :
        with open(FICHIER_JSON, "r", encoding="utf-8") as f :
            contenu = f.read()
            if not contenu.strip() :
                raise FichierVideError(f"Le fichier {FICHIER_JSON} est vide.")
            datasets_charges = json.loads(contenu)
        print (f"Données rechargées depuis {FICHIER_JSON}")
        return datasets_charges
    except FileNotFoundError :
        print (f"Le fichier {FICHIER_JSON} n'existe pas encore. Veuillez d'abord sauvegarder.")
        return None
    except FichierVideError as e :
        print (e)
        return None
    except json.JSONDecodeError :
        print (f"Le fichier {FICHIER_JSON} contient des données invalides. Rechargement annulé.")
        return None

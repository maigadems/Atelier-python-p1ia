from datasets.gestion import DOMAINES, datasets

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

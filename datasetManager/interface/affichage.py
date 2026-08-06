def afficher_dataset(ds, n=None) :
    if n is not None :
        print (f"===Datasets {n}===")
    for cle,valeur in ds.items() :
        print (f"{cle} : {valeur}")

def afficher_datasets(datasets) :
    if not datasets :
        print ("Aucun datasets enregistrer")
    else :
        for n, ds in enumerate(datasets, start=1) :
            afficher_dataset(ds, n)

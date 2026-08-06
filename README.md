# DatasetManager

Application console en Python permettant de gérer une collection de datasets : ajout, affichage, tri, recherche, modification, suppression, calcul de statistiques, et persistance des données au format CSV ou JSON.

Ce projet a été réalisé dans le cadre de l'**Atelier Python (P1 IA)**.

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Structure du projet](#structure-du-projet)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Modèle de données](#modèle-de-données)
- [Gestion des erreurs](#gestion-des-erreurs)
- [Auteur](#auteur)

## Fonctionnalités

- **Ajout** d'un dataset avec saisie et validation de ses métadonnées (nom unique, domaine autorisé, dimensions, taille, format, visibilité).
- **Affichage** de la liste complète des datasets enregistrés.
- **Tri** par nom, domaine, nombre de lignes, nombre de colonnes ou taille.
- **Recherche** par nom (recherche partielle).
- **Modification** et **suppression** d'un dataset, avec confirmation avant suppression.
- **Statistiques** globales : nombre total de datasets, volume de lignes, moyenne de colonnes, répartition public/privé, répartition par format et par domaine.
- **Persistance** des données : sauvegarde et rechargement au format **CSV** ou **JSON**.

## Structure du projet

```
datasetManager/
├── main.py                    # Point d'entrée de l'application
├── data/
│   ├── datasets.csv            # Données sauvegardées au format CSV
│   └── datasets.json           # Données sauvegardées au format JSON
├── datasets/
│   ├── gestion.py               # Logique métier : CRUD sur les datasets
│   └── statistiques.py          # Calcul des statistiques
├── interface/
│   ├── menu.py                  # Affichage du menu principal
│   └── affichage.py             # Affichage formaté des datasets
└── stockage/
    ├── csv_manager.py           # Sauvegarde / chargement CSV
    └── json_manager.py          # Sauvegarde / chargement JSON
```

## Prérequis

- Python 3.8 ou supérieur (aucune dépendance externe requise)

## Installation

```bash
git clone <url-du-repo>
cd repo/datasetManager
```

## Utilisation

Lancer l'application depuis le dossier `datasetManager` :

```bash
python main.py
```

Un menu interactif s'affiche alors dans le terminal :

```
========================================
1.Ajouter un dataset
2.Afficher les datasets
3.Trier
4.Rechercher
5.Modifier
6.Supprimer
7.Statistiques
8.Sauvegarder dans datasets.csv
9.Recharger depuis datasets.csv
10.Sauvegarder dans datasets.json
11.Recharger depuis datasets.json
12.Quitter
========================================
```

Il suffit de saisir le numéro de l'action souhaitée et de suivre les instructions affichées.

## Modèle de données

Chaque dataset est représenté par les métadonnées suivantes :

| Champ        | Type    | Description                                             |
|--------------|---------|----------------------------------------------------------|
| `nom`        | texte   | Nom unique du dataset                                    |
| `domaine`    | texte   | Domaine parmi : Santé, Finance, Agriculture, Transport, Education |
| `lignes`     | entier  | Nombre de lignes                                          |
| `colonnes`   | entier  | Nombre de colonnes                                         |
| `taille_Mo`  | entier  | Taille du dataset en méga-octets                           |
| `format_dts` | texte   | Format du fichier (ex : csv, json)                          |
| `public`     | texte   | Visibilité (`true`/`false`)                                 |

## Gestion des erreurs

L'application valide les saisies utilisateur (entiers, domaines autorisés, noms uniques) et gère proprement les cas d'erreur courants : fichier de sauvegarde absent ou vide, données corrompues lors du chargement, et recherche sans résultat.

## Auteur

**Abdoul Karim MAIGA**

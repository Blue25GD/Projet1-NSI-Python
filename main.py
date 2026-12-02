import json
import os
import sys

db = {}


def menu():
    """
    Propose les choix à l'utilisateur et renvoie ce choix
    :return: "0", "1", "2" en fonction du choix de l'utilisateur
    """
    print("""0-quitter
1-écrire dans le répertoire
2-rechercher dans le répertoire
Votre choix ?""")
    return input()


def load_registry():
    """
    Charge la base de données depuis le fichier registry.json
    :return: void
    """
    global db # db est une variable globale
    if not os.path.isfile("registry.json"): # Verifie si registry.json existe
        db = {}
        return
    try:
        with open("registry.json", "r", encoding="utf-8") as file: # Ouvrir registry.json en lecture
            db = json.load(file) # Charger le fichier json
    except (json.JSONDecodeError, OSError): # Affiche une éventuelle erreur
        db = {}
        print("Erreur lors du chargement du répertoire.")


def save_registry():
    """
    Sauvegarde la base de données dans le fichier registry.json
    :return: void
    """
    with open("registry.json", "w") as file: # Ouvre registry.json en écriture
        json.dump(db, file) # Écrit le json


def read_from_reg():
    """
    Lecture depuis la base de données chargée dans db
    :return: void
    """
    key = input("Entrer un nom : ") # Demande le nom à l'utilisateur le le met dans 'key'
    if key not in db: # Vérifie l'existance de la clé
        print("Inconnu")
        return
    print("Le numéro recherché est :", db[key] + "\n") # Affichage


def write_to_reg(key, value):
    """
    Rajoute une valeur dans db
    :param key: la clé
    :param value: la valeur
    :return: void
    """
    db[key] = value


def add_number():
    """
    Rajoute un numéro de téléphone associé à un nom demandé par l'utilisateur
    :return:
    """
    while True:
        key = input("Nom (0 pour terminer) : ") # Demande le nom
        if key == "0": # Sortir si la clé est "0"
            return
        value = input("Téléphone : ") # Demande le numéro de téléphone
        write_to_reg(key, value) # Écris dans db


def menu_logic():
    """
    Gère le backend menu
    :return:
    """
    match menu(): # Replace les if-else répétitifs
        case "0":
            save_registry()
            sys.exit(0)
        case "1":
            add_number()
            save_registry()
        case "2":
            read_from_reg()
        case _: print("Commande inconnue")


if __name__ == "__main__":
    load_registry()
    while True:
        menu_logic()

import json
import os
import sys

db = {}


def menu():
    print("""0-quitter
1-écrire dans le répertoire
2-rechercher dans le répertoire
Votre choix ?""")
    return input()


def load_registry():
    global db

    if not os.path.isfile("registry.txt"):
        db = {}
        return

    try:
        with open("registry.txt", "r", encoding="utf-8") as file:
            db = json.load(file)
    except (json.JSONDecodeError, OSError):
        db = {}
        print("Erreur lors du chargement du répertoire.")


def save_registry():
    with open("registry.txt", "w") as file:
        json.dump(db, file)


def read_from_reg():
    key = input("Entrer un nom : ")
    if key not in db:
        print("Inconnu")
        return
    print("Le numéro recherché est :", db[key] + "\n")


def write_to_reg(key, value):
    db[key] = value


def add_number():
    while True:
        key = input("Nom (0 pour terminer) : ")
        if key == "0":
            return
        value = input("Téléphone : ")
        write_to_reg(key, value)


def menu_logic():
    match menu():
        case "0":
            save_registry()
            sys.exit(0)
        case "1":
            add_number()
            save_registry()
        case "2":
            read_from_reg()
        case _:
            print("Commande inconnue")


if __name__ == "__main__":
    load_registry()
    while True:
        menu_logic()

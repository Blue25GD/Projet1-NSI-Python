
import json
import os
import sys
import threading
import time

db = {}
db_lock = threading.Lock()


def menu():
    """
    Propose les choix à l'utilisateur et renvoie ce choix.
    """
    print("""0-quitter
1-écrire dans le répertoire
2-rechercher dans le répertoire
Votre choix ?""")
    return input()


def load_registry():
    """
    Charge la base de données depuis registry.json.
    """
    global db

    if not os.path.isfile("registry.json"):
        db = {}
        return

    try:
        with open("registry.json", "r", encoding="utf-8") as file:
            db = json.load(file)

    except (json.JSONDecodeError, OSError):
        db = {}
        print("Erreur lors du chargement du répertoire.")


def save_registry():
    """
    Sauvegarde la base de données dans registry.json.
    """
    with db_lock:
        try:
            # Write to a temporary file first
            with open("registry.tmp", "w", encoding="utf-8") as file:
                json.dump(db, file, ensure_ascii=False)

            # Replace the original file atomically
            os.replace("registry.tmp", "registry.json")

        except OSError as error:
            print("Erreur lors de la sauvegarde :", error)


def autosave():
    """
    Automatically saves the database every 100 ms.
    """
    while True:
        time.sleep(0.1)
        save_registry()



def read_from_reg():
    """
    Lecture depuis la base de données.
    """
    while True:
        key = input("Nom à rechercher (0 pour terminer) : ")

        if key == "0":
            return

        with db_lock:
            if key not in db:
                print("Inconnu")
                continue

            value = db[key]

        print("Le numéro recherché est :", value + "\n")



def write_to_reg(key, value):
    """
    Rajoute une valeur dans db.
    """
    with db_lock:
        db[key] = value


def add_number():
    """
    Rajoute un numéro de téléphone associé à un nom.
    """
    while True:
        key = input("Nom (0 pour terminer) : ")

        if key == "0":
            return

        value = input("Téléphone : ")
        write_to_reg(key, value)


def menu_logic():
    """
    Gère les choix du menu.
    """
    match menu():
        case "0":
            save_registry()
            sys.exit(0)

        case "1":
            add_number()

        case "2":
            read_from_reg()

        case _:
            print("Commande inconnue")


if __name__ == "__main__":
    load_registry()

    # Start automatic saving in the background
    thread = threading.Thread(target=autosave, daemon=True)
    thread.start()

    # Main menu loop
    try:
        while True:
            menu_logic()

    except KeyboardInterrupt:
        print("\nArrêt du programme...")
        save_registry()
        sys.exit(0)

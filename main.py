import os
import sys
from ingest import creer_base_de_donnees
from chat import lancer_chat


def main():
    while True:
        print("\n=== MENU RAG ===")
        print("1. Créer/Mettre à jour la base de données (Lire PDF)")
        print("2. Discuter avec l'IA")
        print("3. Quitter")

        choix = input("Choisis une option (1-3) : ")

        if choix == "1":
            nom_pdf = input("Entrez le nom du fichier PDF (ex: cours.pdf) : ")
            # On appelle la fonction du fichier ingest.py
            chemin_pdf = os.path.join("data", nom_pdf)
            creer_base_de_donnees(chemin_pdf)

        elif choix == "2":
            # On appelle la fonction du fichier chat.py
            lancer_chat()

        elif choix == "3":
            print("Au revoir !")
            sys.exit()
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
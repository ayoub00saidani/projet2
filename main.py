# Application de gestion des taches (console)
# Projet Git / GitHub - Licence 1

taches = []


def afficher_menu():
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("0. Quitter")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")


def ajouter_tache():
    titre = input("Titre de la tache : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches.append(titre)
        print("Tache ajoutee avec succes.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tache pour le moment.")
    else:
        print("\nListe des taches :")
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")

def rechercher_tache():
    mot = input("Mot-cle a rechercher : ").strip().lower()

    if mot == "":
        print("Veuillez saisir un mot-cle.")
    else:
        trouve = False
        for i in range(len(taches)):
            if mot in taches[i].lower():
                print(f"{i + 1}. {taches[i]}")
                trouve = True

        if not trouve:
            print("Aucune tache trouvee.")

def modifier_tache():
    if len(taches) == 0:
        print("Aucune tache a modifier.")
        return

    afficher_taches()
    try:
        numero = int(input("Numero de la tache a modifier : "))
    except ValueError:
        print("Erreur : veuillez saisir un numero valide.")
        return

    if numero < 1 or numero > len(taches):
        print("Erreur : ce numero n'existe pas.")
        return

    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches[numero - 1] = nouveau_titre
        print("Tache modifiee avec succes.")
def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tache a supprimer.")
        return

    afficher_taches()
    try:
        numero = int(input("Numero de la tache a supprimer : "))
    except ValueError:
        print("Erreur : veuillez saisir un numero valide.")
        return

    if numero < 1 or numero > len(taches):
        print("Erreur : ce numero n'existe pas.")
        return

    confirmation = input(f"Supprimer '{taches[numero - 1]}' ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tache supprimee avec succes.")
    else:
        print("Suppression annulee.")

choix = ""
while choix != "0":
    afficher_menu()
    choix = input("Votre choix : ").strip()

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Choix invalide, veuillez reessayer.")

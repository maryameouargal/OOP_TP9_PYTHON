from models import Produit, Client
from sqlite_dao import SqliteDAO

# On tente MySQL si disponible, sinon on garde SQLite
try:
    from mysql_dao import MysqlDAO
    MYSQL_DISPONIBLE = True
except Exception:
    MYSQL_DISPONIBLE = False


def menu():
    print("\n GESTION BOUTIQUE ")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Modifier le prix d'un produit")
    print("4. Ajouter un client")
    print("5. Lister les clients")
    print("6. Chercher un client par email")
    print("0. Quitter")
    return input("Votre choix : ").strip()


def main():
    # Choix de la base
    if MYSQL_DISPONIBLE:
        choix = input("Base de données (1=SQLite, 2=MySQL) [1] : ").strip()
        if choix == "2":
            try:
                dao = MysqlDAO(password="ton_mot_de_passe")
                print("Connecté à MySQL.")
            except Exception as e:
                print(f"Erreur MySQL : {e}\nBascule sur SQLite.")
                dao = SqliteDAO()
        else:
            dao = SqliteDAO()
    else:
        print("MySQL non disponible. Utilisation de SQLite.\n")
        dao = SqliteDAO()

    while True:
        choix = menu()
        try:
            if choix == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix : "))
                id_p = dao.ajouter_produit(Produit(nom, prix))
                print(f"Produit ajouté (id={id_p}).")

            elif choix == "2":
                produits = dao.lister_produits()
                if not produits:
                    print("Aucun produit.")
                for p in produits:
                    print(p)

            elif choix == "3":
                id_p = int(input("ID du produit : "))
                prix = float(input("Nouveau prix : "))
                ok = dao.modifier_prix(id_p, prix)
                print("Prix modifié." if ok else "Produit introuvable.")

            elif choix == "4":
                nom = input("Nom du client : ")
                email = input("Email : ")
                id_c = dao.ajouter_client(Client(nom, email))
                print(f"Client ajouté (id={id_c}).")

            elif choix == "5":
                clients = dao.lister_clients()
                if not clients:
                    print("Aucun client.")
                for c in clients:
                    print(c)

            elif choix == "6":
                email = input("Email à chercher : ")
                c = dao.chercher_client_par_email(email)
                print(c if c else "Aucun client avec cet email.")

            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Choix invalide.")
        except ValueError:
            print("Entrée invalide (nombre attendu).")
        except Exception as e:
            print(f"Erreur : {e}")


if __name__ == "__main__":
    main()
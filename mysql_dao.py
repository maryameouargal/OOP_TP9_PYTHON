from models import Produit, Client

try:
    import mysql.connector
except ImportError:
    mysql.connector = None


class MysqlDAO:
    def __init__(self, host="localhost", user="root", password="", base="boutique"):
        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": base
        }
        self._verifier_module()
        self._creer_tables()

    def _verifier_module(self):
        if mysql.connector is None:
            raise RuntimeError(
                "Le module 'mysql-connector-python' n'est pas installé. "
                "Fais : pip install mysql-connector-python"
            )

    def _connexion(self):
        return mysql.connector.connect(**self.config)

    def _creer_tables(self):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    prix FLOAT NOT NULL
                )
            """)
            curseur.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL
                )
            """)
            conn.commit()

    def ajouter_produit(self, produit: Produit):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )
            conn.commit()
            return curseur.lastrowid

    def lister_produits(self) -> list:
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute("SELECT id, nom, prix FROM produits")
            lignes = curseur.fetchall()
            return [Produit(nom, prix, id) for id, nom, prix in lignes]

    def modifier_prix(self, id_produit: int, nouveau_prix: float):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, id_produit)
            )
            conn.commit()
            return curseur.rowcount > 0

    def ajouter_client(self, client: Client):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )
            conn.commit()
            return curseur.lastrowid

    def lister_clients(self) -> list:
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute("SELECT id, nom, email FROM clients")
            lignes = curseur.fetchall()
            return [Client(nom, email, id) for id, nom, email in lignes]

    def chercher_client_par_email(self, email: str):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "SELECT id, nom, email FROM clients WHERE email = %s", (email,)
            )
            ligne = curseur.fetchone()
            if ligne:
                return Client(ligne[1], ligne[2], ligne[0])
            return None
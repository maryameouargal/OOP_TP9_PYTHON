import sqlite3
from models import Produit, Client


class SqliteDAO:
    def __init__(self, nom_base="boutique.db"):
        self.nom_base = nom_base
        self._creer_tables()

    def _connexion(self):
        # On utilise le context manager pour ne pas oublier de fermer la connexion
        return sqlite3.connect(self.nom_base)

    def _creer_tables(self):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL
                )
            """)
            curseur.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                )
            """)

    def ajouter_produit(self, produit: Produit):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )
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
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, id_produit)
            )
            return curseur.rowcount > 0  # True si une ligne a été modifiée

    def ajouter_client(self, client: Client):
        with self._connexion() as conn:
            curseur = conn.cursor()
            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )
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
                "SELECT id, nom, email FROM clients WHERE email = ?", (email,)
            )
            ligne = curseur.fetchone()
            if ligne:
                return Client(ligne[1], ligne[2], ligne[0])
            return None
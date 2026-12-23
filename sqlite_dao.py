import sqlite3
from models.produit import Produit
from models.client import Client


class SQLiteDAO:

    def __init__(self):
        self.conn = sqlite3.connect("boutique.db")
        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

        self.conn.commit()

    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (?, ?)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (?, ?)",
            (client.nom, client.email)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produits")
        return [
            Produit(*ligne)
            for ligne in self.cursor.fetchall()
        ]

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM clients")
        return [
            Client(*ligne)
            for ligne in self.cursor.fetchall()
        ]

    def rechercher_client(self, email):
        self.cursor.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        )

        ligne = self.cursor.fetchone()

        return Client(*ligne) if ligne else None

    def modifier_prix(self, id_produit, nouveau_prix):
        self.cursor.execute(
            "UPDATE produits SET prix = ? WHERE id = ?",
            (nouveau_prix, id_produit)
        )
        self.conn.commit()

        return self.cursor.rowcount > 0

    def fermer(self):
        self.conn.close()
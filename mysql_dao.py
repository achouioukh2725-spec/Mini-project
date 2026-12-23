import mysql.connector

from models.produit import Produit
from models.client import Client


class MySQLDAO:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_PASSWORD",
            database="boutique"
        )

        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                prix DECIMAL(10,2) NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                email VARCHAR(150) UNIQUE NOT NULL
            )
        """)

        self.conn.commit()

    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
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
            "SELECT * FROM clients WHERE email = %s",
            (email,)
        )

        ligne = self.cursor.fetchone()

        return Client(*ligne) if ligne else None

    def modifier_prix(self, id_produit, nouveau_prix):
        self.cursor.execute(
            "UPDATE produits SET prix = %s WHERE id = %s",
            (nouveau_prix, id_produit)
        )

        self.conn.commit()

        return self.cursor.rowcount > 0

    def fermer(self):
        self.cursor.close()
        self.conn.close()
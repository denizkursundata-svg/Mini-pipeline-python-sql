import sqlite3
from contextlib import closing
from pathlib import Path


class DataBaseManager:
    """Version simple de l'exercice CRUD avec SQLite."""

    def __init__(self, db_name="ventes.db"):
        self.db_name = str(db_name)

    def connector(self):
        return sqlite3.connect(self.db_name)

    def creer_table(self):
        with closing(self.connector()) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS utilisateurs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL UNIQUE
                )
                """
            )
            conn.commit()

    def inserer_utilisateur(self, nom):
        with closing(self.connector()) as conn:
            cursor = conn.execute(
                "INSERT INTO utilisateurs(nom) VALUES (?)", (nom,)
            )
            conn.commit()
            return cursor.lastrowid

    def chercher_utilisateur(self, id_user):
        with closing(self.connector()) as conn:
            return conn.execute(
                "SELECT id, nom FROM utilisateurs WHERE id = ?", (id_user,)
            ).fetchone()

    def lire_utilisateurs(self):
        with closing(self.connector()) as conn:
            return conn.execute(
                "SELECT id, nom FROM utilisateurs ORDER BY id"
            ).fetchall()

    def modifier_utilisateur(self, id_user, nouveau_nom):
        with closing(self.connector()) as conn:
            cursor = conn.execute(
                "UPDATE utilisateurs SET nom = ? WHERE id = ?",
                (nouveau_nom, id_user),
            )
            conn.commit()
            return cursor.rowcount == 1

    def supprimer_utilisateur(self, id_user):
        with closing(self.connector()) as conn:
            cursor = conn.execute(
                "DELETE FROM utilisateurs WHERE id = ?", (id_user,)
            )
            conn.commit()
            return cursor.rowcount == 1


if __name__ == "__main__":
    db = DataBaseManager(Path(__file__).with_name("ventes.db"))
    db.creer_table()
    try:
        db.inserer_utilisateur("John")
    except sqlite3.IntegrityError:
        print("John existe déjà.")
    for utilisateur in db.lire_utilisateurs():
        print(f"ID : {utilisateur[0]} | NOM : {utilisateur[1]}")

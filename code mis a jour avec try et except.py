import logging
import sqlite3
from contextlib import closing
from pathlib import Path


class DataBaseManager:
    """Small SQLite CRUD exercise with a single canonical users schema."""

    def __init__(self, db_name="ventes.db"):
        self.db_name = str(db_name)

    def connector(self):
        return sqlite3.connect(self.db_name)

    def creer_table(self):
        """Create the table and migrate the old 'name' column when safe."""
        with closing(self.connector()) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS utilisateurs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL
                )
                """
            )
            columns = {row[1] for row in cursor.execute("PRAGMA table_info(utilisateurs)")}
            if "name" in columns and "nom" not in columns:
                cursor.execute("ALTER TABLE utilisateurs RENAME COLUMN name TO nom")
                columns.remove("name")
                columns.add("nom")
            if "nom" not in columns:
                raise RuntimeError(
                    "Schéma utilisateurs inattendu. Sauvegardez la base avant toute migration manuelle."
                )
            try:
                cursor.execute(
                    "CREATE UNIQUE INDEX IF NOT EXISTS ux_utilisateurs_nom ON utilisateurs(nom)"
                )
            except sqlite3.IntegrityError as exc:
                raise RuntimeError(
                    "Des noms en doublon existent déjà. Nettoyez-les avant d'activer l'unicité."
                ) from exc
            conn.commit()

    def inserer_utilisateur(self, nom):
        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Le nom doit être une chaîne non vide.")
        with closing(self.connector()) as conn:
            try:
                cursor = conn.execute(
                    "INSERT INTO utilisateurs(nom) VALUES (?)", (nom.strip(),)
                )
                conn.commit()
                return cursor.lastrowid
            except sqlite3.IntegrityError:
                conn.rollback()
                logging.warning("Le nom '%s' existe déjà.", nom)
                return None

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
        if not isinstance(nouveau_nom, str) or not nouveau_nom.strip():
            raise ValueError("Le nouveau nom doit être une chaîne non vide.")
        with closing(self.connector()) as conn:
            try:
                cursor = conn.execute(
                    "UPDATE utilisateurs SET nom = ? WHERE id = ?",
                    (nouveau_nom.strip(), id_user),
                )
                conn.commit()
                return cursor.rowcount == 1
            except sqlite3.IntegrityError:
                conn.rollback()
                return False

    def supprimer_utilisateur(self, id_user):
        with closing(self.connector()) as conn:
            cursor = conn.execute(
                "DELETE FROM utilisateurs WHERE id = ?", (id_user,)
            )
            conn.commit()
            return cursor.rowcount == 1

    def afficher_statut(self):
        with closing(self.connector()) as conn:
            conn.execute("SELECT 1").fetchone()
        print(f"Connexion à {self.db_name} vérifiée.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    db = DataBaseManager(Path(__file__).with_name("ventes.db"))
    db.creer_table()
    db.afficher_statut()

    user_id = db.inserer_utilisateur("John")
    if user_id is not None:
        print(f"Utilisateur créé avec l'identifiant {user_id}.")
    else:
        print("John existe déjà : aucune insertion en double.")

    for utilisateur in db.lire_utilisateurs():
        print(f"ID : {utilisateur[0]} | NOM : {utilisateur[1]}")

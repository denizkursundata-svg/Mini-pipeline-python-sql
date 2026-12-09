import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "code mis a jour avec try et except.py"
SPEC = importlib.util.spec_from_file_location("database_manager", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
DataBaseManager = MODULE.DataBaseManager


class DatabaseManagerTests(unittest.TestCase):
    def test_crud_and_duplicate_protection(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = DataBaseManager(Path(folder) / "test.db")
            manager.creer_table()
            user_id = manager.inserer_utilisateur("Alice")
            self.assertIsNotNone(user_id)
            self.assertIsNone(manager.inserer_utilisateur("Alice"))
            self.assertEqual(manager.chercher_utilisateur(user_id), (user_id, "Alice"))
            self.assertTrue(manager.modifier_utilisateur(user_id, "Alice Doe"))
            self.assertEqual(manager.lire_utilisateurs(), [(user_id, "Alice Doe")])
            self.assertTrue(manager.supprimer_utilisateur(user_id))
            self.assertEqual(manager.lire_utilisateurs(), [])

    def test_legacy_name_column_is_renamed(self):
        import sqlite3

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "legacy.db"
            with sqlite3.connect(path) as connection:
                connection.execute(
                    "CREATE TABLE utilisateurs (id INTEGER PRIMARY KEY, name TEXT)"
                )
                connection.execute("INSERT INTO utilisateurs(name) VALUES ('Bob')")
            manager = DataBaseManager(path)
            manager.creer_table()
            self.assertEqual(manager.lire_utilisateurs(), [(1, "Bob")])


if __name__ == "__main__":
    unittest.main()

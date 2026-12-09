# Mini-pipeline Python / SQLite — exercice CRUD

Exercice d'apprentissage Python orienté programmation objet : une classe `DataBaseManager` gère une petite table SQLite et ses opérations CRUD.

## Objectifs pédagogiques

- Ouvrir et fermer proprement une connexion SQLite.
- Créer une table et inspecter son schéma.
- Insérer, lire, rechercher, modifier et supprimer des enregistrements.
- Utiliser des requêtes paramétrées.
- Gérer les doublons et les erreurs d'intégrité.
- Protéger le code de démonstration avec `if __name__ == "__main__"`.

## Technologies

- Python 3.10+
- SQLite via la bibliothèque standard `sqlite3`
- unittest (bibliothèque standard)

Aucune dépendance externe n'est nécessaire.

## Schéma

La table `utilisateurs` utilise `id` (clé primaire) et `nom` (texte non vide), avec un index unique pour empêcher les doublons.

Le code détecte l'ancien schéma utilisant la colonne `name` et la renomme en `nom` lorsque cela est possible. Si la base contient déjà des doublons, l'index unique n'est pas créé et un message explicite est renvoyé : sauvegarder la base avant tout nettoyage manuel.

## Exécution

```bash
python "code mis a jour avec try et except.py"
```

La base locale `ventes.db` est créée à côté du script. Elle est ignorée par Git et ne doit pas être publiée.

## Tests

```bash
python -m unittest discover -s tests -v
```

Les tests couvrent les opérations CRUD, la prévention des doublons et la migration du nom de colonne historique.

## Fichiers

- `code python.py` : version de l'exercice.
- `code mis a jour avec try et except.py` : version consolidée.
- `tests/test_database_manager.py` : tests automatisés.
- `README.md` : documentation.

Les deux scripts partagent le même schéma et les mêmes règles CRUD. C'est un exercice pédagogique, pas un pipeline Data Engineering de production.

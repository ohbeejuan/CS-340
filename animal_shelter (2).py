"""
animal_shelter.py
CRUD Python module for the Austin Animal Center (AAC) database.

Provides Create, Read, Update and Delete operations on the AAC.animals
collection in MongoDB. Used by the Grazioso Salvare dashboard as the
"Model" layer of the MVC pattern.
"""

from urllib.parse import quote_plus

from pymongo import MongoClient


class AnimalShelter(object):
    """CRUD operations for the animals collection in MongoDB."""

    def __init__(self, username, password,
                 host="localhost", port=27017,
                 db="AAC", collection="animals"):
        """
        Connect to MongoDB and select the database and collection.

        username / password: the MongoDB account (e.g. aacuser)
        host / port: where MongoDB is running. Change these defaults if
                     your Codio environment uses a different host or port.
        db / collection: the database and collection holding the AAC data
        """
        # quote_plus protects against special characters in the password
        uri = "mongodb://%s:%s@%s:%d" % (
            quote_plus(username), quote_plus(password), host, port)
        self.client = MongoClient(uri)
        self.database = self.client[db]
        self.collection = self.database[collection]

    # ------------------------------------------------------------------
    # C in CRUD
    # ------------------------------------------------------------------
    def create(self, data):
        """
        Insert one document.
        Returns True if the insert succeeded, otherwise False.
        """
        if data is None or not isinstance(data, dict):
            raise ValueError("Nothing to save: data must be a dictionary")
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except Exception as e:
            print("Create failed:", e)
            return False

    # ------------------------------------------------------------------
    # R in CRUD
    # ------------------------------------------------------------------
    def read(self, query, projection=None):
        """
        Find documents matching the query.
        An empty query ({}) returns every document.
        Returns a list of dictionaries (an empty list if nothing matches
        or an error occurs), which pandas and the dashboard can use directly.
        """
        if query is None:
            query = {}
        try:
            return list(self.collection.find(query, projection))
        except Exception as e:
            print("Read failed:", e)
            return []

    # ------------------------------------------------------------------
    # U in CRUD
    # ------------------------------------------------------------------
    def update(self, query, new_values):
        """
        Update every document matching the query.
        new_values should use update operators, e.g. {"$set": {"name": "Rex"}}.
        Returns the number of documents modified.
        """
        if query is None or new_values is None:
            raise ValueError("Both query and new_values are required")
        try:
            result = self.collection.update_many(query, new_values)
            return result.modified_count
        except Exception as e:
            print("Update failed:", e)
            return 0

    # ------------------------------------------------------------------
    # D in CRUD
    # ------------------------------------------------------------------
    def delete(self, query):
        """
        Delete every document matching the query.
        Returns the number of documents deleted.
        """
        if query is None:
            raise ValueError("A query is required to delete documents")
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except Exception as e:
            print("Delete failed:", e)
            return 0
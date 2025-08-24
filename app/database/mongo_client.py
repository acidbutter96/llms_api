from pymongo import MongoClient as PyMongo

from app.config import env


class MongoClient(PyMongo):
    def __init__(self):
        super().__init__(env.MONGO_URI)
        self.db = self.get_database("llms_db")

#import connection from mongo
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:2700/")
db = client["fenrir"]
collection = db["names"]

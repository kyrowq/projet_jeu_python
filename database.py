import pymongo

from config import MONGO_URL, DB_NAME

client = pymongo.MongoClient(MONGO_URL)


def connect_db():
	return client[DB_NAME]


def close_db():
	client.close()


def recuperer_persos_db(db):
	return list(db["characters"].find())


def recuperer_monstres_db(db):
	return list(db["monsters"].find())


def get_score_db(db):
	return list(db["scores"].find())


def enregistrer_score(db, score):
	db["scores"].insert_one(score)


def est_nom_unique(nom, db):
	return db["scores"].find_one({"pseudo": nom}) is None
from affichage import afficher_scores
from config import TOP_SCORES_COUNT
from database import get_score_db


def get_top_scores(list_scores):
	tries = sorted(list_scores, key=lambda x: x["manche"], reverse=True)
	return tries[:TOP_SCORES_COUNT]


def afficher_leaderboard(db):
	afficher_scores(get_top_scores(get_score_db(db)))


def afficher_leaderboard_joueur(db, score_joueur):
	afficher_scores(get_top_scores(get_score_db(db) + [score_joueur]))
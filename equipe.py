from config import TEAM_SIZE
from database import recuperer_persos_db
from saisie import get_valid_choice


def create_perso_message(perso):
	return f"{perso['name']} - ATK : {perso['attack']} - HP : {perso['hp']} - DEF : {perso['defense']}"


def get_perso_choice(persos):
	options = [create_perso_message(perso) for perso in persos]
	return get_valid_choice("Choisissez un perso parmi les suivants:", options)


def creer_liste_persos_dispo(persos_db, equipe):
	return [perso for perso in persos_db if perso not in equipe]


def creer_equipe(db):
	persos_db = recuperer_persos_db(db)
	equipe = []
	while len(equipe) < TEAM_SIZE:
		persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
		choix = get_perso_choice(persos_dispo)
		equipe.append(persos_dispo[choix - 1])
	return equipe
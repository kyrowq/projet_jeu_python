import sys

from database import connect_db, close_db
from db_init import init_jeu
from jeu import lancer_jeu
from saisie import get_valid_choice
from scores import afficher_leaderboard

MENU = ["Lancer Jeu", "Afficher LeaderBoard", "Quitter"]


def main():
	init_jeu()
	db = connect_db()
	while True:
		choix = get_valid_choice("Entrez votre choix:", MENU)
		if choix == 1:
			lancer_jeu(db)
		elif choix == 2:
			afficher_leaderboard(db)
		else:
			close_db()
			print("Fermeture du programme")
			sys.exit()


if __name__ == "__main__":
	main()
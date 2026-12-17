from affichage import afficher_score
from combat import lancer_combat_a_mort
from database import enregistrer_score
from equipe import creer_equipe
from joueur import creer_joueur
from saisie import get_valid_choice
from scores import afficher_leaderboard_joueur


def replay():
	return get_valid_choice("Voulez-vous rejouer ?", ["Oui", "Non"]) == 1


def lancer_jeu(db):
	joueur = creer_joueur(db)
	while True:
		equipe = creer_equipe(db)
		joueur.manche = lancer_combat_a_mort(db, joueur, equipe)
		afficher_score(joueur)
		afficher_leaderboard_joueur(db, joueur.to_db_score())
		if not replay():
			break
	enregistrer_score(db, joueur.to_db_score())
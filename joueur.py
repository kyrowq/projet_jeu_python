from database import est_nom_unique


class Joueur:
	def __init__(self, name):
		self.name = name
		self.manche = 0
		self.actual_wave = 0

	def to_db_score(self):
		return {"pseudo": self.name, "manche": self.manche}


def est_nom_valide(nom, db):
	return 3 <= len(nom) <= 20 and est_nom_unique(nom, db)


def recuperer_nom_valide(db):
	while True:
		nom = input("Entrez le nom du joueur: ").strip()
		if est_nom_valide(nom, db):
			return nom
		print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def creer_joueur(db):
	return Joueur(recuperer_nom_valide(db))
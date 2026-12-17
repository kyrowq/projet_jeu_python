import copy
import random

from affichage import afficher_evenements
from database import recuperer_monstres_db


def est_entite_en_vie(entite):
	return entite["hp"] > 0


def recuperer_membres_en_vie(equipe):
	return [membre for membre in equipe if est_entite_en_vie(membre)]


def est_equipe_en_vie(equipe):
	return any(est_entite_en_vie(membre) for membre in equipe)


def selectionner_monstre_aleatoire(monstres):
	# Copie : chaque vague commence avec un monstre en pleine santé
	return copy.deepcopy(random.choice(monstres))


def infliger_degats(atk, defn):
	degats = max(atk["attack"] - defn["defense"], 1)
	defn["hp"] = max(defn["hp"] - degats, 0)
	return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def creer_evenement(message, equipe, monstre):
	"""Photo de l'état du combat après une action."""
	return {"message": message, "team": copy.deepcopy(equipe), "monster": copy.deepcopy(monstre)}


def equipe_attaque_monstre(membres_en_vie, monstre):
	evenements = []
	for membre in membres_en_vie:
		if est_entite_en_vie(monstre):
			message = infliger_degats(membre, monstre)
			evenements.append(creer_evenement(message, membres_en_vie, monstre))
	return evenements


def monstre_attaque_equipe(monstre, equipe):
	if not est_entite_en_vie(monstre):
		return []
	cible = random.choice(recuperer_membres_en_vie(equipe))
	message = infliger_degats(monstre, cible)
	return [creer_evenement(message, equipe, monstre)]


def lancer_vague(joueur, equipe, monstre):
	while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
		evenements = equipe_attaque_monstre(recuperer_membres_en_vie(equipe), monstre)
		evenements += monstre_attaque_equipe(monstre, equipe)
		afficher_evenements(joueur, evenements)
	return est_equipe_en_vie(equipe)


def lancer_combat_a_mort(db, joueur, equipe):
	monstres = recuperer_monstres_db(db)
	joueur.actual_wave = 1
	while est_equipe_en_vie(equipe):
		monstre = selectionner_monstre_aleatoire(monstres)
		if lancer_vague(joueur, equipe, monstre):
			joueur.actual_wave += 1
	return joueur.actual_wave
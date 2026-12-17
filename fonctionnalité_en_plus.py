#Raretés

#   Définir les raretés
#   Un dictionnaire: nom rareté -> proba 


#Items

#   Définir les items
#   Une liste de tuples: nom, type, valeur, rareté)


#Systeme de drop

#   Créer l'inventaire vide du joueur
#   Quand un monstre est tué:
#       tirer un item aléatoire en fonction de la rareté
#       L'item est ajouté à l'inventaire du joueur
#       Afficher le nom, la rareté et l'effet de l'item obtenu


#Choix tour par tour

#   Tant que le monstre et l'équipe sont en vie:
#       Pour chaque personnage en vie, tant que le monstre est en vie:
#           Demander au joueur de choisir entre attaquer, utiliser un item ou passer son tour:
#               Si attaquer:
#                   Infliger des dégâts au monstre
#               Si utiliser un item:
#                   Utiliser un item()
#               Si passer son tour:
#                   Ne rien faire
#               Afficher le résultat de l'action
#       Pour le monstre, tant que l'équipe est en vie:
#           Si le monstre est en vie:
#               Choisir aléatoirement un personnage en vie dans l'équipe
#               Infliger des dégâts au personnage choisi
#               Afficher le résultat de l'action


#Utiliser un item()

#
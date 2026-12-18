#Raretés

#   Définir les raretés
#   Un dictionnaire: nom rareté -> proba 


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
#       (((Pour le monstre, tant que l'équipe est en vie:
#           Si le monstre est en vie:
#               Choisir aléatoirement un personnage en vie dans l'équipe
#               Infliger des dégâts au personnage choisi
#               Afficher le résultat de l'action)))


#Utiliser un item()

#   Si l'inventaire du joueur est vide:
#       Afficher un message d'erreur
#       Revenir au choix de l'action
#   Sinon:
#       Afficher la liste des items et l'option "Retour"
#       Demander un choix au joueur
#       Si "Retour":
#           Revenir au choix de l'action
#       Sinon:
#           Appliquer l'effet de l'item choisi sur le personnage:
#               Soin: ajouter des HP, sans dépasser les HP max
#               Attaque: augmenter l'ATK du peronnage
#               Défense: augmenter la DEF du personnage
#           Retirer l'item de l'inventaire


#Système de sauvegarde

#   Sauvegarder l'état du jeu dans un fichier à chaque vague gagnée:
#       Ecrire les informations de chaque personnage (nom, HP, ATK, DEF, inventaire) et la vague actuelle dans un fichier texte


#Système de chargement

#   Ajout de l'option "Charger une partie" dans le menu principal
#   Si le fichier de sauvegarde n'existe pas:
#       Afficher un message d'erreur et revenir au menu
#   Sinon:
#       Charger l'état du jeu depuis un fichier:
#           Lire les informations de chaque personnage (nom, HP, ATK, DEF, inventaire) et la vague actuelle
#           Recréer le joueur (nom, vague actuelle, inventaire)
#           Recréer les personnages (nom, HP, ATK, DEF, inventaire)
#           Reprendre le combat à la vague sauvegardée

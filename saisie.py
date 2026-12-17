from InquirerPy import inquirer

from affichage import clear_console


def get_valid_choice(message, options):
	"""Affiche un menu et renvoie le numéro choisi (à partir de 1)."""
	clear_console()
	choice = inquirer.select(message=message, choices=options).execute()
	return options.index(choice) + 1
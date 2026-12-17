import os
from time import sleep

from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel

console = Console()


def clear_console():
	# 'nt' correspond à Windows, sinon Linux et macOS
	os.system('cls' if os.name == 'nt' else 'clear')


def creer_titre_tour(joueur):
	titre = f"Tour de {joueur.name} - Vague {joueur.actual_wave}"
	return Panel(Align.center(titre, style="bold blue"), border_style="blue")


def creer_team_panel(equipe):
	texte = "\n".join(f"{m['name']} - HP: {m['hp']}" for m in equipe)
	return Panel(texte, title="🟢 Equipe", border_style="green", expand=True)


def creer_monstre_panel(monstre):
	texte = f"{monstre['name']} - HP: {monstre['hp']}"
	return Panel(texte, title="🔴 Monstre", border_style="red", expand=True)


def creer_infos_panel(message):
	return Panel(message, title="Infos", border_style="yellow", expand=True)


def afficher_evenements(joueur, evenements):
	titre = creer_titre_tour(joueur)
	for evenement in evenements:
		clear_console()
		console.print(titre)
		console.print(Columns([
			creer_team_panel(evenement["team"]),
			creer_infos_panel(evenement["message"]),
			creer_monstre_panel(evenement["monster"]),
		]))
		sleep(2)


def afficher_score(joueur):
	print(f"Score de {joueur.name}: {joueur.manche}")


def afficher_scores(scores):
	for score in scores:
		print(f"{score['pseudo']} : {score['manche']}")
	sleep(3)
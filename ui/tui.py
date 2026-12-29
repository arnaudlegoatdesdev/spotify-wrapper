from typing import Literal
from ui.couleurs import *

from models.artiste import Artiste
from models.historique import Historique
from services.classement_service import classement_artiste, convertir_uniter, classement_musique, uniter_de_temps_possible
from services.statistiques import musique_plus_skipped, artiste_plus_skipped

Top = Literal[5, 10, 20]
def classement_affichage_artistes(historique: Historique,top: Top, uniter: uniter_de_temps_possible = "m") -> None:
    classement_des_artistes = classement_artiste(historique)[:top]
    now = 1
    uniter_choisi = ""

    if not classement_des_artistes:
        print(f"Aucune donnée trouvé")
        return

    match uniter:
        case "ms":
            uniter_choisi = "millisecondes"
        case "s":
            uniter_choisi = "secondes"
        case "m":
            uniter_choisi = "minutes"
        case "h":
            uniter_choisi = "heures"
        case "j":
            uniter_choisi = "jours"

    print(f":\nTop {top} des artistes les plus écouté:\n"
          f"======================================")
    for artiste, ms in classement_des_artistes:
        print(f"{now}: {JAUNE}{artiste.nom}{RESET} avec {JAUNE}{convertir_uniter(ms, uniter):.0f} {uniter_choisi}{RESET}")
        now += 1

def classement_affichage_musiques(historique: Historique, top: Top, uniter: uniter_de_temps_possible = "m") -> None:
    classement_des_musiques = classement_musique(historique)[:top]
    now = 1
    uniter_choisi = ""
    if not classement_des_musiques:
        print(f"Aucune donnée trouvé")
        return

    match uniter:
        case "ms":
            uniter_choisi = "millisecondes"
        case "s":
            uniter_choisi = "secondes"
        case "m":
            uniter_choisi = "minutes"
        case "h":
            uniter_choisi = "heures"
        case "j":
            uniter_choisi = "jours"


    print(f":\nTop {top} des musiques les plus écouté:\n"
          f"======================================")
    for musiques, ms in classement_des_musiques:
        print(f"{now}: {JAUNE}{musiques.titre}{RESET} de {musiques.artiste.nom} avec {JAUNE}{convertir_uniter(ms, uniter):.0f} {uniter_choisi}{RESET}")
        now += 1

def classement_affichage_musiques_skip(historique: Historique, top: Top) -> None:
    classement_des_musiques_skip = musique_plus_skipped(historique)[:top]
    now = 1
    if not classement_des_musiques_skip:
        print(f"Aucune donnée trouvé")
        return

    print(f":\nTop {top} des musiques les plus skipped:\n"
          f"======================================")
    for musiques, skips in classement_des_musiques_skip:
        print(f"{now}: {JAUNE}{musiques.titre}{RESET} de {musiques.artiste.nom} avec {JAUNE}{skips:.0f} skips{RESET}")
        now += 1

def classement_affichage_artistes_skip(historique: Historique, top: Top) -> None:
    classement_des_artistes_skip = artiste_plus_skipped(historique)[:top]
    now = 1
    if not classement_des_artistes_skip:
        print(f"Aucune donnée trouvé")
        return

    print(f":\nTop {top} des artistes les plus skipped:\n"
          f"======================================")
    for artiste, skips in classement_des_artistes_skip:
        print(f"{now}: {JAUNE}{artiste.nom}{RESET} avec {JAUNE}{skips:.0f} skips{RESET}")
        now += 1
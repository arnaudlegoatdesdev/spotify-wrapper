from typing import Literal
from models.historique import Historique
from services.classement_service import classement_artiste, convertir_uniter, classement_musique, uniter_de_temps_possible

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
        print(f"{now}: {artiste.nom} avec {convertir_uniter(ms, uniter):.0f} {uniter_choisi}")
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
        print(f"{now}: {musiques.titre} avec {convertir_uniter(ms, uniter):.0f} {uniter_choisi}")
        now += 1
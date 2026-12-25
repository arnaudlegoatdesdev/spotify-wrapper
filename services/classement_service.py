from typing import Literal, get_args

from models.artiste import Artiste
from models.historique import Historique
from models.musique import Musique

uniter_de_temps_possible = Literal["ms", "s", "m", "h", "j"]

def convertir_uniter(temps_ms, uniter_temps: uniter_de_temps_possible) -> float:
    if uniter_temps not in get_args(uniter_de_temps_possible):
        raise ValueError("Le paramètre n'as pas été respecté")

    match uniter_temps:
        case "ms":
            return temps_ms
        case "s":
            return temps_ms / 1000
        case "m":
            return temps_ms / 1000 / 60
        case "h":
            return temps_ms / 1000 / 60 / 60
        case "j":
            return temps_ms / 1000 / 60 / 60 / 24
        case _:
            pass

def classement_artiste(historique: Historique) -> list[tuple[Artiste, int]]:
    dico = {}
    for ecoute in historique.ecoutes:
        if ecoute.musique.artiste not in dico:
            dico[ecoute.musique.artiste] = 0
        dico[ecoute.musique.artiste] += ecoute.temps_ecoute
    return sorted(list(dico.items()), key=lambda item: item[1], reverse=True)


def classement_musique(historique: Historique) -> list[tuple[Musique, int]]:
    dico = {}
    for ecoute in historique.ecoutes:
        if ecoute.musique not in dico:
            dico[ecoute.musique] = 0
        dico[ecoute.musique] += ecoute.temps_ecoute
    return sorted(list(dico.items()), key=lambda item: item[1], reverse=True)

Top = Literal[5, 10, 20]
def classement_affichage_artistes(historique: Historique,top: Top) -> None:
    classement_des_artistes = classement_artiste(historique)[:top]
    now = 1
    if not classement_des_artistes:
        print(f"Aucune donnée trouvé")
        return


    print(f":\nTop {top} des artistes les plus écouté:\n"
          f"======================================")
    for artiste, ms in classement_des_artistes:
        print(f"{now}: {artiste.nom} avec {convertir_uniter(ms, "m"):.0f} minutes")
        now += 1
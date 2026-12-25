from typing import Literal, get_args

from models.artiste import Artiste
from models.historique import Historique
from models.musique import Musique

def calculer_nbr_skips(historique: Historique) -> int:
    nbr_skip = 0

    for ecoute in historique.ecoutes:
        if ecoute.skipped:
            nbr_skip += 1

    return nbr_skip

def calculer_pct_skips(historique: Historique) -> float:

    if len(historique.ecoutes) == 0:
        raise ValueError("Erreur: données non valide/vide")

    return float((calculer_nbr_skips(historique) / len(historique.ecoutes)) * 100)

def musique_plus_skipped(historique: Historique) -> list[tuple[Musique, int]]:
    dico = {}

    for ecoute in historique.ecoutes:
        if ecoute.musique not in dico:
            dico[ecoute.musique] = 0

        if ecoute.skipped:
            dico[ecoute.musique] += 1

    return sorted(list(dico.items()), key=lambda item: item[1], reverse=True)

def artiste_plus_skipped(historique: Historique) -> list[tuple[Artiste, int]]:
    dico = {}

    for ecoute in historique.ecoutes:
        if ecoute.musique.artiste not in dico:
            dico[ecoute.musique.artiste] = 0

        if ecoute.skipped:
            dico[ecoute.musique.artiste] += 1

    return sorted(list(dico.items()), key=lambda item: item[1], reverse=True)

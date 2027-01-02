from typing import Literal, get_args
from datetime import datetime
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

def classement_jour_ecoute(historique: Historique) -> list[tuple[int, int]]:
    dico = {}

    for ecoute in historique.ecoutes:
        jour = ecoute.date.weekday()

        if jour not in dico:
            dico[jour] = 0

        dico[jour] += ecoute.temps_ecoute

    return sorted(list(dico.items()), key=lambda index: index[1], reverse=True)

def classement_heure_ecoute(historique: Historique) -> list[tuple[int, int]]:
    dico = {}

    for ecoute in historique.ecoutes:
        heure = ecoute.date.hour

        if heure not in dico:
            dico[heure] = 0

        dico[heure] += ecoute.temps_ecoute

    return sorted(list(dico.items()), key=lambda index: index[1], reverse=True)

def classement_mois_ecoute(historique: Historique) -> list[tuple[int, int]]:
    dico = {}

    for ecoute in historique.ecoutes:
        mois = ecoute.date.month

        if mois not in dico:
            dico[mois] = 0

        dico[mois] += ecoute.temps_ecoute

    return sorted(list(dico.items()), key=lambda index: index[1], reverse=True)

def classement_temps_moyen_ecoute(historique: Historique) -> int:
    liste = []
    try:
        for ecoute in historique.ecoutes:
            date = ecoute.date.date()

            if date not in liste:
                liste.append(date)

        return int((historique.ecoute_totale())/len(liste))

    except ValueError:
        raise ValueError("Erreur: probablement manque de données")

def plus_grand_jour_ecoute(historique: Historique) -> list[tuple[datetime, int]]:
    dico = {}
    try:
        for ecoute in historique.ecoutes:
            if ecoute.date.date() not in dico:
                dico[ecoute.date.date()] = 0

            dico[ecoute.date.date()] += ecoute.temps_ecoute

        return sorted(list(dico.items()), key=lambda index: index[1], reverse=True)

    except ValueError:
        raise ValueError("Erreur: levé dans la fonction 'plus_grand_jour_ecoute()'")

def classement_musique_consecutives(historique: Historique):
    dico = {}
    precedent: Musique | None = None
    compteur = 0

    for ecoute in historique.ecoutes:
        if ecoute.musique not in dico:
            dico[ecoute.musique] = 0

        if precedent == ecoute.musique:
            compteur += 1
        else:
            compteur = 1

        precedent = ecoute.musique

        if compteur > dico[precedent]:
            dico[precedent] = compteur

    return sorted(list(dico.items()), key=lambda index: index[1], reverse=True)

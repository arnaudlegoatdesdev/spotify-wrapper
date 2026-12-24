from datetime import datetime
from models.ecoutes import Ecoutes
from typing import Literal, get_args

class Historique:
    def __init__(self, ecoutes: list[Ecoutes]):
        self.__ecoutes = ecoutes

    def filtrer_par_annee(self, annees: list[int]) -> Historique:
        for annee in annees:
            if not isinstance(annee, int) or datetime.today().year < annee:
                raise ValueError("Au moins une date introduite n'est pas correcte")

        ecoutes_filtrer = []
        for ecoute in self.__ecoutes:
            if ecoute.date.year in annees:
                ecoutes_filtrer.append(ecoute)

        return Historique(ecoutes_filtrer)

    def filtrer_par_titre(self, titre_de_musique: str) -> Historique:
        ecoutes_filtrer = []
        for ecoute in self.__ecoutes:
            try:
                if titre_de_musique.strip().lower() in ecoute.musique.titre.strip().lower():
                    ecoutes_filtrer.append(ecoute)
            except AttributeError:
                continue
            except TypeError:
                continue
        return Historique(ecoutes_filtrer)

    def filtrer_par_artiste(self, nom_artiste: str) -> Historique:
        ecoutes_filtrer = []
        for ecoute in self.__ecoutes:
            try:
                if nom_artiste.strip().lower() in ecoute.musique.artiste.nom.strip().lower():
                    ecoutes_filtrer.append(ecoute)
            except AttributeError:
                continue
            except TypeError:
                continue
        return Historique(ecoutes_filtrer)

    @property
    def nombre_unique_musiques(self) -> int:
        nombre_unique = []
        for ecoute in self.__ecoutes:
            if ecoute.musique.id_musique not in nombre_unique:
                nombre_unique.append(ecoute.musique.id_musique)
        return len(nombre_unique)

    @property
    def nombre_unique_artistes(self) -> int:
        nombre_unique = []
        for ecoute in self.__ecoutes:
            if ecoute.musique.artiste.nom not in nombre_unique:
                nombre_unique.append(ecoute.musique.artiste.nom)
        return len(nombre_unique)

    @property
    def nombre_totale_musique(self) -> int:
        return len(self.__ecoutes)

    uniter_de_temps_possible = Literal["ms", "s", "m", "h", "j"]
    def ecoute_totale(self, uniter_de_temps: uniter_de_temps_possible) -> float:
        if uniter_de_temps not in get_args(self.uniter_de_temps_possible):
            raise ValueError("Le paramètre n'as pas été respecté")

        temps_totale = float(0)
        for ecoute in self.__ecoutes:
            if isinstance(ecoute.temps_ecoute, int):
                temps_totale += ecoute.temps_ecoute

        match uniter_de_temps:
            case "ms":
                return temps_totale
            case "s":
                return temps_totale / 1000
            case "m":
                return temps_totale / 1000 / 60
            case "h":
                return temps_totale / 1000 / 60 / 60
            case "j":
                return temps_totale / 1000 / 60 / 60 / 24
            case _:
                pass
import datetime
from models.musique import Musique

class Historique:
    def __init__(self, musique: Musique, date: datetime, temps_ecoute: int, skipped: bool):
        self.__musique = musique
        self.__date = date
        self.__temps_ecoute = temps_ecoute
        self.__skipped = skipped
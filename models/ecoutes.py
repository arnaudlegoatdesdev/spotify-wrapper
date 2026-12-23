from datetime import datetime
from models.musique import Musique

class Ecoutes:
    def __init__(self, musique: Musique, date: datetime, temps_ecoute: int, skipped: bool):
        self.__musique = musique
        self.__date = date
        self.__temps_ecoute = temps_ecoute
        self.__skipped = skipped

    @property
    def musique(self) -> Musique:
        return self.__musique

    @property
    def date(self) -> datetime:
        return self.__date

    @property
    def temps_ecoute(self) -> int:
        return self.__temps_ecoute

    @property
    def skipped(self) -> bool:
        return self.__skipped
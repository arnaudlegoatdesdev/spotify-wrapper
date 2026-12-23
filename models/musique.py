from models.artiste import Artiste

class Musique:
    def __init__(self, titre: str, artiste: Artiste):
        self.__titre = titre
        self.__artiste = artiste

    @property
    def titre(self) -> str:
        return self.__titre

    @property
    def artiste(self) -> Artiste:
        return self.__artiste

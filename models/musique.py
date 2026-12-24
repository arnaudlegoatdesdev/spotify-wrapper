from models.artiste import Artiste

class Musique:
    def __init__(self, titre: str, artiste: Artiste, id_musique: str):
        self.__titre = titre
        self.__artiste = artiste
        self.__id_musique = id_musique

    @property
    def titre(self) -> str:
        return self.__titre

    @property
    def artiste(self) -> Artiste:
        return self.__artiste

    @property
    def id_musique(self) -> str:
        return self.__id_musique

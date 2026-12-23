from models.artiste import Artiste

class Musique:
    def __init__(self, titre: str, artiste: Artiste):
        self.__titre = titre
        self.__artiste = artiste
class Artiste:
    def __init__(self, nom: str):
        self.__nom = nom

    @property
    def nom(self) -> str:
        return self.__nom
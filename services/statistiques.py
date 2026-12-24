from models.ecoutes import Ecoutes
from typing import Literal, get_args

Uniter_de_temps = Literal["ms", "s", "m", "h", "j"]

def ecoute_totale(ecoutes: list[Ecoutes], uniter_de_temps: Uniter_de_temps) -> float:
    if uniter_de_temps not in get_args(Uniter_de_temps):
        raise ValueError("Le paramètre n'as pas été respecté")

    temps_totale = float(0)
    for ecoute in ecoutes:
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

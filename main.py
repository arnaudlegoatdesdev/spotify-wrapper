from models.artiste import Artiste
from models.ecoutes import Ecoutes
from models.historique import Historique
from models.musique import Musique
from datetime import datetime
from repositories.load import load_json, load_data

data = load_json("repositories/Streaming_History_Audio_2023-2026_0.json")
artistes, musiques, ecoutes = load_data()

print(Historique(ecoutes).filtrer_par_annee([2025, 2024]).ecoute_totale("h"))
print(Historique(ecoutes).filtrer_par_titre("papaoutai").ecoute_totale("m"))
print(Historique(ecoutes).filtrer_par_artiste("Stromae").ecoute_totale("m"))
print(Historique(ecoutes).nombre_unique_musiques)
print(Historique(ecoutes).nombre_unique_artistes)
print(Historique(ecoutes).nombre_totale_musique)
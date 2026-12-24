from models.artiste import Artiste
from models.ecoutes import Ecoutes
from models.musique import Musique
from datetime import datetime
from repositories.load import load_json, load_data
from services.statistiques import ecoute_totale

data = load_json("repositories/Streaming_History_Audio_2023-2026_0.json")
artistes, musiques, ecoutes = load_data()

print(ecoute_totale(ecoutes, "j"))
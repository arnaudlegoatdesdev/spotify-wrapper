from models import historique
from models.artiste import Artiste
from models.ecoutes import Ecoutes
from models.historique import Historique
from models.musique import Musique
from datetime import datetime
from repositories.load import load_json, load_data
from services.classement_service import convertir_uniter, classement_artiste, classement_musique, classement_affichage_artistes

data = load_json("repositories/Streaming_History_Audio_2023-2026_0.json")
artistes, musiques, ecoutes = load_data()
historique_total = Historique(ecoutes)

classement_affichage_artistes(historique_total, 2000)
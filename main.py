from ui.tui import classement_affichage_artistes, classement_affichage_musiques
from models.historique import Historique
from repositories.load import load_json, load_data
from services.statistiques import calculer_nbr_skips, calculer_pct_skips, musique_plus_skipped, artiste_plus_skipped

data = load_json("repositories/Streaming_History_Audio_2023-2026_0.json")
artistes, musiques, ecoutes = load_data()
historique_total = Historique(ecoutes)

classement_affichage_artistes(historique_total, 5, "h")
classement_affichage_musiques(historique_total, 20, "s")
print(calculer_nbr_skips(historique_total))
print(calculer_pct_skips(historique_total))
print(musique_plus_skipped(historique_total)[:20])
print(artiste_plus_skipped(historique_total)[:20])
from ui.tui import classement_affichage_artistes, classement_affichage_musiques, classement_affichage_musiques_skip, classement_affichage_artistes_skip
from models.historique import Historique
from repositories.load import load_json, load_data
from services.statistiques import calculer_nbr_skips, calculer_pct_skips

artistes, musiques, ecoutes = load_data()
historique_total = Historique(ecoutes)

classement_affichage_artistes(historique_total, 5, "h")
classement_affichage_musiques(historique_total, 100, "m")
#print(calculer_nbr_skips(historique_total))
#print(calculer_pct_skips(historique_total))
classement_affichage_musiques_skip(historique_total, 20)
classement_affichage_artistes_skip(historique_total, 5)
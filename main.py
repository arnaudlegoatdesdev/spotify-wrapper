from ui.tui import classement_affichage_artistes, classement_affichage_musiques, classement_affichage_musiques_skip, classement_affichage_artistes_skip
from models.historique import Historique
from repositories.load import load_json, load_data
from services.statistiques import calculer_nbr_skips, calculer_pct_skips, classement_jour_ecoute, classement_heure_ecoute, classement_mois_ecoute, classement_temps_moyen_ecoute, plus_grand_jour_ecoute, classement_musique_consecutives
from services.classement_service import convertir_uniter

artistes, musiques, ecoutes = load_data()
historique_total = Historique(ecoutes)

#classement_affichage_artistes(historique_total, 10, "h")
#classement_affichage_musiques(historique_total, 10, "m")
#print(calculer_nbr_skips(historique_total))
#print(calculer_pct_skips(historique_total))
#classement_affichage_musiques_skip(historique_total, 20)
#classement_affichage_artistes_skip(historique_total, 5)

#print(classement_jour_ecoute(historique_total))
#print(classement_mois_ecoute(historique_total))
#print(classement_temps_moyen_ecoute(historique_total))
#print(convertir_uniter(classement_temps_moyen_ecoute(historique_total), "m"))
#print(plus_grand_jour_ecoute(historique_total))
print(classement_musique_consecutives(historique_total)[:10])
import json
from datetime import datetime
from models.artiste import Artiste
from models.musique import Musique
from models.ecoutes import Ecoutes

def load_json(path: str):

    try:
        with open(path, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        raise FileNotFoundError

def load_data():
    datas_json = load_json("repositories/Streaming_History_Audio_2023-2026_0.json")

    artistes = {}
    musiques = {}
    ecoutes = []

    for data in datas_json:

        nom_artiste = data["master_metadata_album_artist_name"]
        id_musique = data["spotify_track_uri"]
        titre_musique = data["master_metadata_track_name"]
        date_ecoute = datetime.fromisoformat(data["ts"])
        try:
            temps_ecoute = int(data["ms_played"])
        except TypeError:
            print("TypeError: temps d'écoute inconnu")
            continue
        try:
            is_skipped = data["skipped"]
        except KeyError:
            print("KeyError: une musique ne possède pas la valeure 'skipped' probablement car c'est une vieille donnée")
            continue

        if nom_artiste not in artistes:
            artistes[nom_artiste] = Artiste(nom_artiste)

        if id_musique not in musiques:
            musiques[id_musique] = Musique(titre_musique, artistes[nom_artiste], id_musique)

        ecoutes.append(Ecoutes(musiques[id_musique], date_ecoute, temps_ecoute, is_skipped))

    return artistes, musiques, ecoutes
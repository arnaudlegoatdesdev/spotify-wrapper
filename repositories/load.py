import json
from datetime import datetime
from json import JSONDecodeError

from models.artiste import Artiste
from models.musique import Musique
from models.ecoutes import Ecoutes
from pathlib import Path

def load_json(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except json.JSONDecodeError:
        raise ValueError(f"Le fichier: {path.name} est corrompu et/ou n'est pas valide")

def load_data(path_dossier: str = "repositories/Spotify Extended Streaming History"):
    folder = Path(path_dossier)
    datas_json = []

    if not list(folder.glob("*json")):
        raise FileNotFoundError("Aucun fichier json dans le path")

    for fichier in folder.glob("Streaming_History_Audio_*.json"):
            datas_json.extend(load_json(fichier))

    if not datas_json:
        raise FileNotFoundError("Aucune données trouvé")

    artistes = {}
    musiques = {}
    ecoutes = []

    for data in datas_json:

        nom_artiste = data["master_metadata_album_artist_name"]
        id_musique = data["spotify_track_uri"]
        titre_musique = data["master_metadata_track_name"]
        date_ecoute = datetime.fromisoformat(data["ts"]).astimezone()

        if not id_musique:
            continue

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

    return artistes, musiques, sorted(ecoutes, key=lambda index: index.date)
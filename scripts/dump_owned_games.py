###### standard library imports ######
import json
import os

###### 3rd party imports ######
from dotenv import load_dotenv
import requests

###### local imports ######



load_dotenv()

steam_api = os.getenv("steam_key")
steam_ID = os.getenv("steam_id")

params = {
    "key": steam_api,
    "steamid": steam_ID,
    "include_appinfo": 1,
    "format": "json"
}

url = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"

response = requests.get(url, params=params)

response.raise_for_status()

with open("data/steam_raw.json", "w") as f:
    json.dump(response.json(), f, indent=4)
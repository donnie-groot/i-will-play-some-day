###### standard library imports ######
import json
import time

###### 3rd party imports ######
import requests

###### local imports ######
# from module import something


with open("data/steam_raw.json", "r") as f:
    steam_data = json.load(f)

games = steam_data["response"]["games"]


url = "https://store.steampowered.com/api/appdetails"

app_details = {}

for game in games:
    app_id = game["appid"]
    response = requests.get(url, params={"appids": app_id}, timeout=10)
    time.sleep(2)

    response.raise_for_status()
    details = response.json()

    if not details[str(app_id)]["success"]:
        continue

    app_details[app_id] = details[str(app_id)]["data"]
    

with open("data/appdetails.json", "w") as f:
    json.dump(app_details, f, indent=4 )


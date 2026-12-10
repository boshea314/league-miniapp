from dotenv import load_dotenv
import os
import requests
from mssql_python import connect

load_dotenv()
key = os.getenv("RIOT_API_KEY")
SQL_Pword = os.getenv('SQL_PASSWORD')

conn = connect(f"Server=localhost;Database=league;UID=sa;PWD={SQL_Pword};Encrypt=yes;TrustServerCertificate=yes")
cursor = conn.cursor()

def get_puuid(game_name, tag):
    response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag}",
                           headers={"X-Riot-Token": key})

    
    puuid = response.json().get("puuid")

    return puuid

def get_match_id(puuid):
    response = requests.get(f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids",
                            headers={"X-Riot-Token": key})

    return response.json()


players = [("Pale Breezy", "Peezy"), ("Text Input", "NA1"), ("Mogged Twin", "bad1")]


for game_name, tag in players:
    puuid = get_puuid(game_name, tag)
    print (puuid)
    match_ids = get_match_id(puuid)
    print(len(match_ids))
    cursor.execute(
       """IF NOT EXISTS (SELECT 1 FROM raw.tracked_players WHERE puuid = ?)
        INSERT INTO raw.tracked_players (puuid, game_name, tag) VALUES (?, ?, ?)""",
        (puuid, puuid, game_name, tag)
    )


    




conn.commit()




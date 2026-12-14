from wsgiref import headers

from dotenv import load_dotenv
import os
import requests
from mssql_python import connect
import time


load_dotenv()
key = os.getenv("RIOT_API_KEY")
SQL_Pword = os.getenv('SQL_PASSWORD')


conn = connect(f"Server=localhost;Database=league;UID=sa;PWD={SQL_Pword};Encrypt=yes;TrustServerCertificate=yes")
cursor = conn.cursor()

def get_account_by_puuid(puuid):
    response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-puuid/{puuid}",
                            headers={"X-Riot-Token": key}) 
    response.raise_for_status()

    data = response.json()
    game_name = data.get("gameName")
    tag = data.get("tagLine")

    return game_name, tag
    

def get_puuid(game_name, tag):
    response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag}",
                           headers={"X-Riot-Token": key})

    response.raise_for_status()

    puuid = response.json().get("puuid")

    return puuid

def get_match_id(puuid):
    response = requests.get(f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids",
                            headers={"X-Riot-Token": key})
    response.raise_for_status()

    return response.json()

def get_match(match_id):
    time.sleep(1.2)
    response = requests.get(f"https://americas.api.riotgames.com/lol/match/v5/matches/{match_id}",
                            headers={"X-Riot-Token": key})

    response.raise_for_status()
        
    return response.text

def refresh_player_names(cursor):
    cursor.execute("SELECT puuid FROM raw.tracked_players")
    rows = cursor.fetchall()

    for row in rows:
        puuid = row[0]
        game_name, tag = get_account_by_puuid(puuid)
        cursor.execute(
            "UPDATE raw.tracked_players SET game_name = ?, tag = ? WHERE puuid = ?",
            (game_name, tag, puuid),
        )
        time.sleep(1.2)

#list to add new players/accs
players = []



for game_name, tag in players:
    puuid = get_puuid(game_name, tag)
    print(puuid)
    cursor.execute(
        """IF NOT EXISTS (SELECT 1 FROM raw.tracked_players WHERE puuid = ?)
        INSERT INTO raw.tracked_players (puuid, game_name, tag) VALUES (?, ?, ?)""",
        (puuid, puuid, game_name, tag),
    )
conn.commit()


refresh_player_names(cursor)
conn.commit()

cursor.execute("SELECT puuid FROM raw.tracked_players")
tracked = cursor.fetchall()

for row in tracked:
    puuid = row[0]
    match_ids = get_match_id(puuid)
    print(len(match_ids))
    for match_id in match_ids:
        cursor.execute("SELECT 1 FROM raw.matches WHERE match_id = ?", [match_id])
        if cursor.fetchone():
            continue
        match_data = get_match(match_id)
        time.sleep(1.2)
        print(match_id)
        cursor.execute(
            """IF NOT EXISTS (SELECT 1 FROM raw.matches WHERE match_id = ?)
            INSERT INTO raw.matches (match_id, match_data) VALUES (?, ?)""",
            (match_id, match_id, match_data),
        )
    conn.commit()
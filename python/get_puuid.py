from dotenv import load_dotenv
import os
import requests


load_dotenv()
key = os.getenv("RIOT_API_KEY")

game_name = "Pale Breezy"
tag = "Peezy"

response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag}",
                        headers={"X-Riot-Token": key})

print (response.status_code)
print (response.json())

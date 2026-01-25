import requests
import json


request = "https://api.chucknorris.io/jokes/random"

try:
    answer = requests.get(request)
    if answer.status_code==200:
        json_answer = answer.json()
        print("\n" + json_answer["value"])
except requests.exceptions.RequestException as e:
    print ("Hakua ei voitu suorittaa.")
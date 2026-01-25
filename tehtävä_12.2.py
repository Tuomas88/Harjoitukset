import requests

city = input("Ilmoita kaupunki: ").strip()
country = input("Ilmoita maatunnus: ").strip().upper()

key = ""

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": f"{city}, {country}",
    "appid": key,
    "units": "metric"
}

try:
    response = requests.get(url, params=params)
    if response.status_code == 200:
        tieto = response.json()
        kuvaus = tieto["weather"][0]["description"]
        lämpötila = tieto["main"]["temp"]
        print("\n" + kuvaus)
        print("\nLämpötila on " + str(lämpötila) + " astetta")

except requests.exceptions.RequestException as e:
    print("Hakua ei voitu suorittaa.")
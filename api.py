import requests


def get_weather(lat, long):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    return data["current"]["temperature_2m"]

print(f"Weather of Paris :{get_weather(48.85, 2.35)}")
print(f"Weather of Bangalore :{get_weather(12.97, 77.59)}")
print(f"Weather of Sathyamangalam :{get_weather(11.5, 77.24)}")
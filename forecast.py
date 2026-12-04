import requests

def get_forecast(latitude, longitude):
    url = f'https://api.met.no/weatherapi/locationforecast/2.0/documentation#!/data/get_compact{latitude},{longitude}'
    response = requests.get(url)
    return response.json()
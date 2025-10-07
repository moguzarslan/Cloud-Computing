import requests
from dotenv import load_dotenv
import os
import json

# Load API credentials from .env file
load_dotenv(dotenv_path="ticketmaster.env")
API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError("API_KEY not found in ticketmaster.env")

city = "London"
keyword = "music"
url = f'https://app.ticketmaster.com/discovery/v2/events.json?apikey={API_KEY}&keyword={keyword}&city={city}'

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    events = data.get('_embedded', {}).get('events', [])
    if not events:
        print(f"No events found in {city}.")
    for event in events:
        name = event.get('name')
        date = event.get('dates', {}).get('start', {}).get('localDate')
        venue = event.get('_embedded', {}).get('venues', [{}])[0].get('name')
        print(f"Event: {name}\nDate: {date}\nVenue: {venue}\n{'-'*40}")
else:
    print(f"Error: {response.status_code} - {response.text}")
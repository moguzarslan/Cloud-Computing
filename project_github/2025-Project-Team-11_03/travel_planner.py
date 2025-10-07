import os
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv
import requests
from amadeus import Client, ResponseError
import json
import argparse

# --- Hardcoded city to IATA mapping for demo ---
CITY_TO_IATA = {
    'London': 'LON',
    'Paris': 'PAR',
    'Berlin': 'BER',
    'Rome': 'ROM',
    'Amsterdam': 'AMS',
}

# --- Example values ---
city = 'London'
origin = 'BCN'  
keyword = 'music'

# Next Saturday and Sunday

today = datetime.today()
days_until_saturday = (5 - today.weekday()) % 7
saturday = today + timedelta(days=days_until_saturday)
sunday = saturday + timedelta(days=1)
departure_date = saturday.strftime('%Y-%m-%d')
return_date = sunday.strftime('%Y-%m-%d')

# --- Load Amadeus credentials and initialize client ---
load_dotenv(dotenv_path=".env")
AMADEUS_API_KEY = os.getenv('AMADEUS_API_KEY')
AMADEUS_API_SECRET = os.getenv('AMADEUS_API_SECRET')
TICKETMASTER_API_KEY = os.getenv('TICKETMASTER_API_KEY')

amadeus = Client(
    client_id=AMADEUS_API_KEY,
    client_secret=AMADEUS_API_SECRET
)

def get_flight_offers(origin, destination, departure_date, return_date):
    try:
        response = amadeus.shopping.flight_offers_search.get(
            originLocationCode=origin,
            destinationLocationCode=destination,
            departureDate=departure_date,
            returnDate=return_date,
            adults=1,
            currencyCode='EUR',
            max=1
        )
        return response.data
    except ResponseError as error:
        print(f"Error for {destination}: {error}")
        return None

def get_events(city, keyword):
    url = f'https://app.ticketmaster.com/discovery/v2/events.json?apikey={TICKETMASTER_API_KEY}&keyword={keyword}&city={city}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get('_embedded', {}).get('events', [])
    else:
        print(f"Error fetching events: {response.status_code} - {response.text}")
        return []

def parse_args():
    parser = argparse.ArgumentParser(description="Travel Planner: Combine flight and event data.")
    parser.add_argument('--city', type=str, default='London', help='Destination city (e.g., London)')
    parser.add_argument('--origin', type=str, default='BCN', help='Origin IATA code (e.g., BCN)')
    parser.add_argument('--departure', type=str, default=None, help='Departure date (YYYY-MM-DD)')
    parser.add_argument('--return_date', type=str, default=None, help='Return date (YYYY-MM-DD)')
    parser.add_argument('--keyword', type=str, default='music', help='Event keyword (e.g., music)')
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    city = args.city
    origin = args.origin
    keyword = args.keyword

    # Handle dates
    if args.departure and args.return_date:
        departure_date = args.departure
        return_date = args.return_date
    else:
        today = datetime.today()
        days_until_saturday = (5 - today.weekday()) % 7
        saturday = today + timedelta(days=days_until_saturday)
        sunday = saturday + timedelta(days=1)
        departure_date = saturday.strftime('%Y-%m-%d')
        return_date = sunday.strftime('%Y-%m-%d')

    # --- Integration logic ---
    dest_iata = CITY_TO_IATA.get(city)
    if not dest_iata:
        raise ValueError(f"No IATA code mapping for city: {city}")

    flight_offers = get_flight_offers(origin, dest_iata, departure_date, return_date)
    events = get_events(city, keyword)

    # --- Normalize and combine results ---
    combined = {
        "city": city,
        "dates": {
            "departure": departure_date,
            "return": return_date
        },
        "flights": [],
        "events": []
    }

    if flight_offers:
        for offer in flight_offers:
            combined["flights"].append({
                "origin": offer['itineraries'][0]['segments'][0]['departure']['iataCode'],
                "destination": offer['itineraries'][0]['segments'][-1]['arrival']['iataCode'],
                "price": offer['price']['total'],
                "currency": offer['price']['currency'],
                "carrier": offer.get('validatingAirlineCodes', [''])[0],
                "depart_date": departure_date,
                "return_date": return_date
            })

    for event in events:
        combined["events"].append({
            "name": event.get('name'),
            "date": event.get('dates', {}).get('start', {}).get('localDate'),
            "venue": event.get('_embedded', {}).get('venues', [{}])[0].get('name'),
            "category": event.get('classifications', [{}])[0].get('segment', {}).get('name'),
            "url": event.get('url')
        })

    print(json.dumps(combined, indent=2))

    # Save to file
    with open('combined_results.json', 'w') as f:
        json.dump(combined, f, indent=2) 
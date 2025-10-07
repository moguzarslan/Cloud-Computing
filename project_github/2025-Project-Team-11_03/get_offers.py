from amadeus import Client, ResponseError
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

# Load API credentials from .env file
load_dotenv(dotenv_path="amadeus.env")
API_KEY = os.getenv('API_KEY')
API_SECRET = os.getenv('API_SECRET')

# Initialize Amadeus client
amadeus = Client(
    client_id=API_KEY,
    client_secret=API_SECRET
)

# Origin and destination cities
origin = 'BCN'  # Barcelona
destinations = ['LON', 'PAR', 'BER', 'ROM', 'AMS']

# Upcoming Sunday and Monday
today = datetime.today()
days_until_saturday = (5 - today.weekday()) % 7
saturday = today + timedelta(days=days_until_saturday)
sunday = saturday + timedelta(days=1)
departure_date = saturday.strftime('%Y-%m-%d')
return_date = sunday.strftime('%Y-%m-%d')

# Function to fetch cheapest roundtrip flights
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

# Query and display prices
for destination in destinations:
    print(f"\nLooking up flights from {origin} to {destination} on {departure_date} → {return_date}")
    offers = get_flight_offers(origin, destination, departure_date, return_date)
    if offers:
        offer = offers[0]
        price = offer['price']['total']
        currency = offer['price']['currency']
        print(f"++ {destination}: {price} {currency}")
    else:
        print("No flights found.")


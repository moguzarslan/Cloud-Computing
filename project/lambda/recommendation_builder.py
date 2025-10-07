import os
import json
import logging
import requests
from datetime import datetime, timedelta, UTC
from decimal import Decimal
import boto3

# === Logging Setup ===
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# === Load Config from Environment ===
TICKETMASTER_API_KEY = os.environ["TICKETMASTER_API_KEY"]
AMADEUS_API_KEY = os.environ["AMADEUS_API_KEY"]
AMADEUS_API_SECRET = os.environ["AMADEUS_API_SECRET"]
DYNAMODB_TABLE = os.environ["DYNAMODB_TABLE"]
DEPARTURE_CITIES = [city.strip() for city in os.environ["DEPARTURE_CITIES"].split(',')]
CITY_IATA_CODES = json.loads(os.environ["CITY_IATA_CODES"])

# === AWS DynamoDB Setup ===
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(DYNAMODB_TABLE)

# === STEP 1: Fetch Events for Each Departure City ===
def fetch_events(cities, size_per_city=3):
    all_events = []
    url = "https://app.ticketmaster.com/discovery/v2/events.json"

    for city in cities:
        params = {
            'apikey': TICKETMASTER_API_KEY,
            'size': size_per_city,
            'city': city
        }
        try:
            res = requests.get(url, params=params).json()
            events = res.get('_embedded', {}).get('events', [])
            all_events.extend(events)
            logger.info(f"✅ Found {len(events)} events in {city}")
        except Exception as e:
            logger.error(f"❌ Error fetching events for {city}: {e}")
    return all_events

# === STEP 2: Get Amadeus Auth Token ===
def get_amadeus_token():
    url = 'https://test.api.amadeus.com/v1/security/oauth2/token'
    res = requests.post(url, data={
        'grant_type': 'client_credentials',
        'client_id': AMADEUS_API_KEY,
        'client_secret': AMADEUS_API_SECRET
    })
    return res.json()['access_token']

# === STEP 3: Get Flight Offer ===
def get_flight(airport_from, airport_to, date, token):
    url = 'https://test.api.amadeus.com/v2/shopping/flight-offers'
    headers = {'Authorization': f'Bearer {token}'}
    params = {
        'originLocationCode': airport_from,
        'destinationLocationCode': airport_to,
        'departureDate': date,
        'adults': 1,
        'max': 1
    }
    res = requests.get(url, headers=headers, params=params).json()
    return res['data'][0] if 'data' in res else None

# === STEP 4: Get Hotel IDs ===
def get_hotel_ids(city_code, token):
    url = f"https://test.api.amadeus.com/v1/reference-data/locations/hotels/by-city"
    headers = {'Authorization': f'Bearer {token}'}
    params = {'cityCode': city_code}
    try:
        res = requests.get(url, headers=headers, params=params).json()
        return [hotel['hotelId'] for hotel in res.get('data', [])]
    except Exception as e:
        logger.error(f"❌ Failed to fetch hotel IDs for {city_code}: {e}")
        return []

# === STEP 5: Get Hotel Offers ===
def get_hotel_offers(hotel_ids, checkin_date, checkout_date, token):
    url = "https://test.api.amadeus.com/v3/shopping/hotel-offers"
    headers = {'Authorization': f'Bearer {token}'}
    params = {
        'hotelIds': ','.join(hotel_ids[:5]),
        'checkInDate': checkin_date,
        'checkOutDate': checkout_date,
        'adults': 1,
        'roomQuantity': 1
    }
    try:
        res = requests.get(url, headers=headers, params=params).json()
        return res['data'][0] if 'data' in res and len(res['data']) > 0 else None
    except Exception as e:
        logger.error(f"❌ Failed to fetch hotel offers: {e}")
        return None

# === STEP 6: Save to DynamoDB with Overwrite Logging ===
def save_to_dynamo(event, flight, hotel, event_city, departure_city):
    event_date = event['dates']['start']['localDate']
    pk = f"DEST#{event_city}#DATE#{event_date}"
    sk = f"EVENT#{event['id']}#FROM#{departure_city.upper()}"
    total_price = Decimal(str(
        float(flight['price']['total']) +
        float(hotel['offers'][0]['price']['total']) +
        120
    ))

    item = {
        'PK': pk,
        'SK': sk,
        'eventInfo': {
            'name': event['name'],
            'type': event['classifications'][0]['segment']['name'],
            'venue': event['_embedded']['venues'][0]['name'],
            'date': event_date,
            'price': Decimal("120")
        },
        'flightInfo': {
            'from': departure_city,
            'to': event_city,
            'departure': flight['itineraries'][0]['segments'][0]['departure']['at'],
            'return': 'N/A',
            'price': Decimal(flight['price']['total']),
            'airline': flight['validatingAirlineCodes'][0]
        },
        'hotelInfo': {
            'name': hotel['hotel']['name'],
            'checkIn': hotel['offers'][0]['checkInDate'],
            'checkOut': hotel['offers'][0]['checkOutDate'],
            'priceTotal': Decimal(hotel['offers'][0]['price']['total']),
            'nights': 2
        },
        'departureCity': departure_city,
        'totalPrice': total_price,
        'currency': flight['price']['currency'],
        'createdAt': datetime.now(UTC).isoformat(),
        'score': Decimal("0.85"),
        'durationDays': 2,
        'filtersUsed': {
            'eventType': event['classifications'][0]['segment']['name'],
            'budgetMax': 600,
            'departureCity': departure_city
        }
    }

    response = table.put_item(Item=item, ReturnValues='ALL_OLD')
    if 'Attributes' in response:
        logger.info(f"🔁 Updated: {sk}")
    else:
        logger.info(f"🆕 Inserted: {sk}")

# === Lambda Handler ===
def lambda_handler(event, context):
    logger.info("📅 Scheduled travel recommendation update starting...")
    events = fetch_events(DEPARTURE_CITIES)
    token = get_amadeus_token()

    for event in events:
        try:
            event_date = event['dates']['start']['localDate']
            event_city = event['_embedded']['venues'][0]['city']['name']
            destination_code = CITY_IATA_CODES.get(event_city)

            if not destination_code:
                logger.warning(f"⚠️ No IATA code for destination {event_city}. Skipping.")
                continue

            checkout_date = (datetime.strptime(event_date, "%Y-%m-%d") + timedelta(days=2)).strftime("%Y-%m-%d")
            hotel_ids = get_hotel_ids(destination_code, token)
            hotel = get_hotel_offers(hotel_ids, event_date, checkout_date, token)

            if not hotel:
                logger.warning(f"❌ No hotel found in {event_city}. Skipping.")
                continue

            for departure_city in DEPARTURE_CITIES:
                if departure_city.lower() == event_city.lower():
                    logger.info(f"⏭️ Skipping same-city route: {departure_city}")
                    continue

                departure_code = CITY_IATA_CODES.get(departure_city)
                if not departure_code:
                    logger.warning(f"⚠️ No IATA code for departure city {departure_city}. Skipping.")
                    continue

                flight = get_flight(departure_code, destination_code, event_date, token)
                if not flight:
                    logger.warning(f"❌ No flight from {departure_city} to {event_city}. Skipping.")
                    continue

                save_to_dynamo(event, flight, hotel, event_city, departure_city)

        except Exception as e:
            logger.error(f"❌ Error processing event: {e}")

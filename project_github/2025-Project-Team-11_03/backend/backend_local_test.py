import os
import json
import requests
import boto3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Optional
from botocore.exceptions import ClientError
from fastapi.responses import JSONResponse

# Load environment variables (optional)
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

# AWS Setup
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ.get('DYNAMODB_TABLE'))

# API Keys
TICKETMASTER_API_KEY = os.environ.get('TICKETMASTER_API_KEY')
AMADEUS_API_KEY = os.environ.get('AMADEUS_API_KEY')
AMADEUS_API_SECRET = os.environ.get('AMADEUS_API_SECRET')
CITY_IATA_CODES = eval(os.environ.get('CITY_IATA_CODES'))


class RecommendationRequest(BaseModel):
    startDate: str
    endDate: str
    eventType: Optional[str] = None
    city: Optional[str] = None


def get_amadeus_token():
    url = 'https://test.api.amadeus.com/v1/security/oauth2/token'
    res = requests.post(url, data={
        'grant_type': 'client_credentials',
        'client_id': AMADEUS_API_KEY,
        'client_secret': AMADEUS_API_SECRET
    })
    return res.json()['access_token']


def get_hotel_ids(city_code, token):
    url = f"https://test.api.amadeus.com/v1/reference-data/locations/hotels/by-city"
    headers = {'Authorization': f'Bearer {token}'}
    params = {'cityCode': city_code}
    try:
        res = requests.get(url, headers=headers, params=params).json()
        return [hotel['hotelId'] for hotel in res.get('data', [])]
    except Exception as e:
        print(f"❌ Failed to fetch hotel IDs for {city_code}: {e}")
        return []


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
        print(f"❌ Failed to fetch hotel offers: {e}")
        return None


def search_dynamodb(start_date: str, end_date: str, event_type: Optional[str] = None, city: Optional[str] = None):
    start_dt = datetime.strptime(start_date, "%Y-%m-%d")
    end_dt = datetime.strptime(end_date, "%Y-%m-%d")
    response = table.scan()
    results = []

    for item in response.get('Items', []):
        event_date = datetime.strptime(item['eventInfo']['date'], "%Y-%m-%d")
        if start_dt <= event_date <= end_dt:
            if event_type and item['eventInfo']['type'].lower() != event_type.lower():
                continue
            if city and item['flightInfo']['to'].lower() != city.lower():
                continue
            results.append(item)
    return results


def fetch_new_recommendations(start_date: str, end_date: str, event_type: Optional[str], city: Optional[str]):
    token = get_amadeus_token()
    url = "https://app.ticketmaster.com/discovery/v2/events.json"
    params = {
        'apikey': TICKETMASTER_API_KEY,
        'startDateTime': f"{start_date}T00:00:00Z",
        'endDateTime': f"{end_date}T23:59:59Z",
        'size': 2
    }
    if event_type:
        params['classificationName'] = event_type
    if city:
        params['city'] = city

    events = []
    try:
        res = requests.get(url, params=params).json()
        events = res.get('_embedded', {}).get('events', [])
    except Exception as e:
        print(f"❌ Error fetching events: {e}")

    recommendations = []
    for event in events:
        try:
            average_event_price = get_average_event_price(event['id'])

            event_date = event['dates']['start']['localDate']
            event_city = event['_embedded']['venues'][0]['city']['name']
            destination_code = CITY_IATA_CODES.get(event_city)
            if not destination_code:
                continue

            flight_url = 'https://test.api.amadeus.com/v2/shopping/flight-offers'
            flight_params = {
                'originLocationCode': 'LON',
                'destinationLocationCode': destination_code,
                'departureDate': event_date,
                'adults': 1,
                'max': 1
            }
            flight_res = requests.get(flight_url, headers={'Authorization': f'Bearer {token}'}, params=flight_params).json()
            if not flight_res.get('data'):
                continue
            flight = flight_res['data'][0]

            hotel_ids = get_hotel_ids(destination_code, token)
            if not hotel_ids:
                continue

            checkout_date = (datetime.strptime(event_date, "%Y-%m-%d") + timedelta(days=2)).strftime("%Y-%m-%d")
            hotel = get_hotel_offers(hotel_ids, event_date, checkout_date, token)
            if not hotel:
                continue
            total_price = Decimal(str(
                float(flight['price']['total']) +
                float(hotel['offers'][0]['price']['total']) +
                average_event_price
            ))

            rec = {
                'eventInfo': {
                    'name': event['name'],
                    'type': event['classifications'][0]['segment']['name'],
                    'venue': event['_embedded']['venues'][0]['name'],
                    'date': event_date,
                    'price': Decimal(str(average_event_price))
                },
                'flightInfo': {
                    'from': 'London',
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
                'totalPrice':total_price,
                'currency': flight['price']['currency']
            }
            recommendations.append(rec)
        except Exception as e:
            print(f"⚠️ Error processing event: {e}")
    return recommendations


def get_average_event_price(event_id):
    url = f'https://app.ticketmaster.com/discovery/v2/events/{event_id}.json?apikey={TICKETMASTER_API_KEY}'
    try:
        response = requests.get(url)
        if response.status_code != 200:
            return 0
        data = response.json()
        if 'priceRanges' in data:
            price_info = data['priceRanges'][0]  # Take the first price range
            min_price = price_info['min']
            max_price = price_info['max']
            currency = price_info['currency']
            return (min_price + max_price) / 2
    except Exception as e:
        print(f"⚠️ Error getting event price: {e}")
    return 0


@app.post("/recommendations")
def get_recommendations(req: RecommendationRequest):
    try:
        results = search_dynamodb(req.startDate, req.endDate, req.eventType, req.city)
        if  not results:
            results = fetch_new_recommendations(req.startDate, req.endDate, req.eventType, req.city)
        return JSONResponse(content=json.loads(json.dumps(results, default=lambda x: float(x) if isinstance(x, Decimal) else x)))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend_local_test:app", host="127.0.0.1", port=8000, reload=True)
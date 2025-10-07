import os
import datetime
from decimal import Decimal
import logging

import boto3
import requests
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import Optional
from botocore.exceptions import ClientError
import json
import time


# Logging setup
logger = logging.getLogger()
logger.setLevel('DEBUG')

logger.debug("Starting Lambda function")

# AWS Setup
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ.get('DYNAMODB_TABLE'))

# API Keys
TICKETMASTER_API_KEY = os.environ.get('TICKETMASTER_API_KEY')
AMADEUS_API_KEY = os.environ.get('AMADEUS_API_KEY')
AMADEUS_API_SECRET = os.environ.get('AMADEUS_API_SECRET')
CITY_IATA_CODES = eval(os.environ.get('CITY_IATA_CODES'))


class RecommendationRequest(BaseModel):
    start_date: str
    end_date: str
    event_type: Optional[str] = None
    city: Optional[str] = None
    departure_city: Optional[str] = 'Barcelona'


def get_amadeus_token():
    logger.info("Getting Amadeus API token")
    url = 'https://test.api.amadeus.com/v1/security/oauth2/token'
    res = requests.post(url, data={
        'grant_type': 'client_credentials',
        'client_id': AMADEUS_API_KEY,
        'client_secret': AMADEUS_API_SECRET
    })
    logger.info("Received Amadeus token")
    return res.json()['access_token']


def search_dynamodb(start_date: str, end_date: str, event_type: Optional[str] = None, city: Optional[str] = None, departure_city: Optional[str] = 'Barcelona'):
    logger.info("Searching DynamoDB for existing recommendations")
    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")
        response = table.scan()
        recommendations = []

        for item in response.get('Items', []):
            event_date = datetime.strptime(item['eventInfo']['date'], "%Y-%m-%d")
            if start_dt <= event_date <= end_dt:
                if event_type and item['eventInfo']['type'].lower() != event_type.lower():
                    continue
                if city and item['flightInfo']['to'].lower() != city.lower():
                    continue
                if departure_city and item['flightInfo']['from'].lower() != departure_city.lower():
                    continue
                recommendations.append(item)

        logger.info(f"Found {len(recommendations)} matching recommendations in DynamoDB")
        return recommendations
    except ClientError as e:
        logger.error(f"DynamoDB query failed: {e}")
        raise e


def get_hotel_ids(city_code, token):
    logger.info(f"Fetching hotel IDs for city code {city_code}")
    url = "https://test.api.amadeus.com/v1/reference-data/locations/hotels/by-city"
    headers = {'Authorization': f'Bearer {token}'}
    params = {'cityCode': city_code}
    try:
        res = requests.get(url, headers=headers, params=params).json()
        ids = [hotel['hotelId'] for hotel in res.get('data', [])]
        logger.info(f"Found {len(ids)} hotel IDs")
        return ids
    except Exception as e:
        logger.error(f"Failed to fetch hotel IDs for {city_code}: {e}")
        return []


def get_hotel_offers(hotel_ids, checkin_date, checkout_date, token):
    logger.info(f"Fetching hotel offers for check-in {checkin_date} and check-out {checkout_date}")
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
        logger.info("Fetched hotel offers")
        return res['data'][0] if 'data' in res and len(res['data']) > 0 else None
    except Exception as e:
        logger.error(f"Failed to fetch hotel offers: {e}")
        return None


def fetch_new_recommendations(start_date: str, end_date: str, event_type: Optional[str] = None, city: Optional[str] = None, departure_city: Optional[str] = 'Barcelona'):
    logger.info(f"Fetching new recommendations from {departure_city or 'BCN'} to {city or 'any'}")
    token = get_amadeus_token()
    url = "https://app.ticketmaster.com/discovery/v2/events.json"
    params = {
        'apikey': TICKETMASTER_API_KEY,
        'startDateTime': f"{start_date}T00:00:00Z",
        'endDateTime': f"{end_date}T23:59:59Z",
        'size': 1
    }
    if event_type:
        params['classificationName'] = event_type
    if city:
        params['city'] = city

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        events = response.json().get('_embedded', {}).get('events', [])
        recommendations = []

        for event in events:
            try:
                event_date = event['dates']['start']['localDate']
                event_city = event['_embedded']['venues'][0]['city']['name']
                destination_code = CITY_IATA_CODES.get(event_city)
                if not destination_code:
                    continue
                origin_code = CITY_IATA_CODES.get(departure_city, 'BCN')
                flight_params = {
                    'originLocationCode': origin_code,
                    'destinationLocationCode': destination_code,
                    'departureDate': event_date,
                    'adults': 1,
                    'max': 1
                }
                flight_response = requests.get(
                    'https://test.api.amadeus.com/v2/shopping/flight-offers',
                    headers={'Authorization': f'Bearer {token}'},
                    params=flight_params
                )
                flight_response.raise_for_status()
                if not flight_response.json().get('data'):
                    continue
                flight = flight_response.json()['data'][0]

                hotel_ids = get_hotel_ids(destination_code, token)
                if not hotel_ids:
                    continue
                checkout_date = (datetime.strptime(event_date, "%Y-%m-%d") + timedelta(days=2)).strftime("%Y-%m-%d")
                hotel = get_hotel_offers(hotel_ids, event_date, checkout_date, token)
                if not hotel:
                    continue

                recommendation = {
                    'eventInfo': {
                        'name': event['name'],
                        'type': event['classifications'][0]['segment']['name'],
                        'venue': event['_embedded']['venues'][0]['name'],
                        'date': event_date,
                        'price': 120
                    },
                    'flightInfo': {
                        'from': departure_city or 'Barcelona',
                        'to': event_city,
                        'departure': flight['itineraries'][0]['segments'][0]['departure']['at'],
                        'return': 'N/A',
                        'price': float(flight['price']['total']),
                        'airline': flight['validatingAirlineCodes'][0]
                    },
                    'hotelInfo': {
                        'name': hotel['hotel']['name'],
                        'checkIn': hotel['offers'][0]['checkInDate'],
                        'checkOut': hotel['offers'][0]['checkOutDate'],
                        'priceTotal': float(hotel['offers'][0]['price']['total']),
                        'nights': 2
                    },
                    'totalPrice': float(flight['price']['total']) + float(hotel['offers'][0]['price']['total']) + 120,
                    'currency': flight['price']['currency']
                }

                recommendations.append(recommendation)
            except Exception as e:
                logger.warning(f"Error processing event: {e}")
                continue

        logger.info(f"Fetched {len(recommendations)} new recommendations")
        return recommendations
    except Exception as e:
        logger.error(f"Failed to fetch new recommendations: {e}")
        raise e

def decimal_safe(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError


def lambda_handler(event, context):
    logger.info("Lambda handler invoked")
    try:
        body = json.loads(event['body'])
        operation = event['requestContext']['http']['method']

        if operation == 'POST':
            recommendations = search_dynamodb(
                body['startDate'],
                body['endDate'],
                body.get('eventType'),
                body.get('city'),
                body.get('departureCity') or 'Barcelona'
            )
            if len(recommendations)<9:
                recommendations = fetch_new_recommendations(
                    body['startDate'],
                    body['endDate'],
                    body.get('eventType'),
                    body.get('city'),
                    body.get('departureCity') or 'Barcelona'
            )
            return {
                'statusCode': 200,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps(recommendations, default=decimal_safe)
            }

    except Exception as e:
        logger.error(f"Lambda handler error: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

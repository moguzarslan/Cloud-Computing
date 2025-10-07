Environment file should be like below. While deploying the lambda with deployment script you should give env file as variable
``` 
LAMBDA_NAME=TravelRecommendationUpdater
REGION=us-east-1
ROLE=arn:aws:iam::{your_account_id}:role/LabRole
HANDLER=recommendation_builder.lambda_handler
RUNTIME=python3.11
ZIP_FILE=lambda_package.zip
RULE_NAME=DailyTravelUpdate
SCHEDULE="cron(0/5 * * * ? *)"
TICKETMASTER_API_KEY=yourapikey
AMADEUS_API_KEY=yourapikey
AMADEUS_API_SECRET=yourapisecret
DEPARTURE_CITIES=Paris,London,Amsterdam,Berlin,Barcelona,Madrid,Rome,Brussels,Vienna,Lisbon
CITY_IATA_CODES='{"Paris": "PAR", "London": "LON", "Amsterdam": "AMS", "Berlin": "BER", "Barcelona": "BCN", "Madrid": "MAD", "Rome": "ROM", "Brussels": "BRU", "Vienna": "VIE", "Lisbon": "LIS"}'
DYNAMODB_TABLE=TravelRecommendations
```
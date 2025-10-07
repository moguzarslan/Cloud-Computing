#!/bin/bash

set -e # exit on first error

source $1

# Build key="value" pairs safely
ENVIRONMENT_VARIABLES=()
for var in TICKETMASTER_API_KEY AMADEUS_API_KEY AMADEUS_API_SECRET REGION DEPARTURE_CITIES DYNAMODB_TABLE; do
  ENVIRONMENT_VARIABLES+=("${var}=\"${!var}\"")
done

# Manually append the escaped CITY_IATA_CODES
ENVIRONMENT_VARIABLES+=("CITY_IATA_CODES='${CITY_IATA_CODES}'")

# Join variables with comma
ENVIRONMENT=$(IFS=, ; echo "${ENVIRONMENT_VARIABLES[*]}")
# === Clean up ===
rm -f $ZIP_FILE

rm -rf venv
rm -f $ZIP_FILE

# Set up virtualenv
python3.9 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
deactivate

# Package site-packages (dependencies)
cd venv/lib/python3.9/site-packages
zip -r9 ../../../../$ZIP_FILE . > /dev/null
cd ../../../../

zip -g $ZIP_FILE backend.py > /dev/null

LAMBDA_ARN=`aws lambda create-function \
  --function-name travelAppBackend \
  --zip-file fileb://$ZIP_FILE \
  --handler backend.lambda_handler \
  --runtime python3.9 \
  --timeout 600 \
  --role ${ROLE} \
  --environment "Variables={${ENVIRONMENT}}" \
  | jq -r '.FunctionArn'`

echo "LAMBDA_ARN: ${LAMBDA_ARN}"

STATEMENT_ID=`uuidgen`
echo "STATEMENT_ID: ${STATEMENT_ID}"

aws lambda add-permission \
    --function-name travelAppBackend \
    --principal apigateway.amazonaws.com \
    --statement-id "${STATEMENT_ID}" \
    --action lambda:InvokeFunction

API_ID=$(aws apigatewayv2 create-api \
  --name "TravelAppApiGateway" \
  --protocol-type HTTP \
  --cors-configuration 'AllowOrigins=["*"],AllowMethods=["OPTIONS","GET","POST","PUT","DELETE"],AllowHeaders=["Content-Type","Authorization","X-Amz-Date","X-Api-Key","X-Amz-Security-Token"]' \
  | jq -r '.ApiId')

echo "✅ API Created with ID: $API_ID"

echo "API_ID ${API_ID}"

INTEGRATION_ID=`aws apigatewayv2 create-integration \
    --api-id ${API_ID} \
    --integration-type AWS_PROXY \
    --integration-uri ${LAMBDA_ARN} \
    --integration-method ANY \
    --payload-format-version 2.0 \
    | jq -r '.IntegrationId' `

echo "INTEGRATION_ID: ${INTEGRATION_ID}"


for ROUTE in  POST ; do
    aws apigatewayv2 create-route \
        --api-id ${API_ID} \
        --route-key "${ROUTE} /" \
        --target "integrations/${INTEGRATION_ID}"
done


STAGE="production"
aws apigatewayv2 create-stage \
     --api-id ${API_ID} \
     --stage-name ${STAGE} \
     --no-auto-deploy

aws apigatewayv2 create-deployment \
    --api-id ${API_ID} \
    --stage-name ${STAGE}


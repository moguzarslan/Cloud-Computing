#!/bin/bash

set -e

source $1

# Load saved variables
TABLE=$(jq -r '.table' variables.json)
API_ID=$(jq -r '.url' variables.json | cut -d/ -f3 | cut -d. -f1)
STAGE="production"

echo "Deleting API Gateway: $API_ID"
aws apigatewayv2 delete-api \
  --api-id ${API_ID} \
  --region ${REGION}

echo "Deleting Lambda Function: $LAMBDA"
aws lambda delete-function \
  --function-name ${LAMBDA} \
  --region ${REGION}

echo "Deleting DynamoDB Table: $TABLE"
aws dynamodb delete-table \
  --table-name ${TABLE} \
  --region ${REGION}

echo "Cleanup complete!"

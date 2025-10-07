#!/bin/bash

TABLE_NAME="TravelRecommendations"
REGION="us-east-1" # change to your region if needed

echo "Creating DynamoDB table: $TABLE_NAME in $REGION..."

aws dynamodb create-table \
    --table-name "$TABLE_NAME" \
    --attribute-definitions \
        AttributeName=PK,AttributeType=S \
        AttributeName=SK,AttributeType=S \
    --key-schema \
        AttributeName=PK,KeyType=HASH \
        AttributeName=SK,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --region "$REGION"

echo "✅ Table creation initiated. Use 'aws dynamodb describe-table --table-name $TABLE_NAME --region $REGION' to check status."
